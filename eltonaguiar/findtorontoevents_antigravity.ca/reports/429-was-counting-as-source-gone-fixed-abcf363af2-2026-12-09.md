# A 429 was counting as the source being gone — fixed in `abcf363af2`

The previous cycle's validation ended with the honest verdict that the cooldown fix stopped the warning spam but did
not restore coverage, and named the next lever: *a 429 is not the source being gone.* This is that lever, and the
defect was in the line above the breaker.

## The defect, one branch
```python
# _http_get, before
if 400 <= resp.status_code < 500:
    if source:
        _record_failure(source)      # 429 lands here
    return None                       # and returns with no retry
```
**429 — Too Many Requests — is inside `400 <= status < 500`.** So a single throttle response recorded a failure and
gave up, against a docstring that said *"No retry on 4xx"* as if only hard 4xx existed. 5xx behaved the same way via
`raise_for_status() → HTTPError → one failure, no retry`.

## What that cost, on two runs today
```
[1/20]  BTC  [WARN] Source 'binance'      disabled ... after 3 failures
[4/20]  DOGE [WARN] Source 'binance_spot' disabled ... after 3 failures
[17/20] NEAR [WARN] Source 'coingecko'    disabled ... after 3 failures
Scan complete: 19 symbols analyzed, 9 raw signals, 6 picks (deduped)
Sources used: okx
```
**Three transient responses in the first four symbols** removed two sources; the remaining sixteen symbols were
analysed on one. And this is why the cooldown fix (`20f92d7bc03a`) could not help — the loop moves faster than 120 s
per pass, so nothing re-queried those sources; the log has **zero `cooldown elapsed` lines**.

## The fix
429 and 5xx now **retry once** (honouring `Retry-After` up to 10 s) and record a failure **only when the retry also
fails**. Other 4xx keep the immediate-failure path.

Verified with the HTTP layer stubbed:

| scenario | requests | sleeps | failures | result |
|---|---|---|---|---|
| 429 → 200 | 2 | 1 | **0** | data returned (was: 1 failure, no retry) |
| 429 → 429 | 2 | 1 | 1 | None, not disabled |
| 404 | 1 | 0 | 1 | None, no retry (unchanged) |
| 500 → 200 | 2 | 1 | **0** | data returned |
| 200 | 1 | 0 | 0 | data |
| 3 hard failures | — | — | 3 | **still disables** — breaker intact |

## Validation owed
The next copy-trader run must show **fewer `disabled` lines and a `Sources used:` list longer than `okx`** — or an
explicit statement that the throttle was genuinely sustained. Until then this is `PENDING_VALIDATION`.

## Rule this adds
*A status-code range is not a failure taxonomy.* `4xx` mixes "you are wrong" (401/403/404) with "you are early"
(429), and one code path cannot treat them alike. Any retry/breaker logic must split them before it counts them.
