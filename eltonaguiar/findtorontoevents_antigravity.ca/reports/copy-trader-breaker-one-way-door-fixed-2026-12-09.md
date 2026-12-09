# The copy-trader source breaker was a one-way door — 2026-12-09 (wakeup 106)

**Landed `20f92d7bc03a`** in `copy_trader_intel/coinglass_scraper.py`. Validation owed (see the end).

## The defect, in four lines
```python
_source_disabled: Dict[str, bool] = {}
_FAILURE_THRESHOLD = 3

def _record_failure(source):
    _source_failures[source] = _source_failures.get(source, 0) + 1
    if _source_failures[source] >= _FAILURE_THRESHOLD:
        _source_disabled[source] = True                      # set, never cleared
        print(f"    [WARN] Source '{source}' disabled after {_source_failures[source]} failures")

def _record_success(source):
    _source_failures[source] = 0                             # counter only

def _is_disabled(source):
    return _source_disabled.get(source, False)
```
Every caller gates on `_is_disabled(...)` **before** making the request (23 call sites: `cg_v3`, `cg_v2`,
`binance`, `binance_spot`, `okx`, `bybit`). So once a source is disabled it is never called again,
`_record_success` never runs for it, and **the latch is permanent for the process**. The two halves of the
health tracker disagree: one writes a flag nothing reads back, the other resets a counter that no longer matters.

## What it costs, measured live on run #6949 (job 148212485604)
```
[4/20]  DOGE [WARN] Source 'binance_spot' disabled after 3 failures
[13/20] PEPE [WARN] Source 'coingecko'    disabled after 3 failures
[14/20] ARB  src=okx LS:1.42 Fund:-1.5e-4 -- no signals (neutral)
[15/20] OP   src=okx ... no signals (neutral)
[16/20] APT  src=okx ... no signals (neutral)
[19/20] ATOM src=okx ... no signals (neutral)
```
Three transient errors in the first four symbols cost `binance_spot` the remaining sixteen; the same for
`coingecko` at thirteen. Every later symbol then analysed a **single surviving source** and returned neutral.
That is the mechanism behind the earlier "12 of 19 sources return 0" census — not twelve independent outages.

Second bug in the same block: the warning sits inside the `>= threshold` branch, so it re-printed on every
later failure (`after 3`, then `4`, then `5`). **The message count over-stated the number of disable events** —
"disabled after 5 failures" was one disable and two echoes.

## The fix
Disable is a **cooldown**, not a latch:
- `_disabled_until[source] = time.time() + COPYSIGNAL_DISABLE_COOLDOWN_S` (default **120 s**, overridable);
- one warning per transition, not per failure;
- `_record_success` clears the latch as well as the counter;
- `_is_disabled` is **half-open**: when the cooldown elapses it drops the flag, resets the counter and lets the
  next call try again.
- The end-of-scan summary read `_source_disabled` directly and would have raised `NameError` after the rename; it
  now reports the sources still cooling down.

Verified standalone before shipping: 2 failures stay open · 3 disable with exactly one line · further failures do
not re-print (counter still increments) · a success re-arms immediately · an elapsed cooldown returns `False` and
resets the counter. No test pinned the old latch — `tests/test_copy_trader_main_stubbed_run.py` imports the module
but never touches the breaker, and the two `*failover*` tests exercise a different health monitor.

`ci-tests` covers `copy_trader_intel/*.py`, so the push to main triggers the suite.

## Validation owed — not a green result yet
Run #6949 was already in flight before the commit and therefore carries the old code. The next copy-trader run
must show **either** a re-enable line (`cooldown elapsed, retrying`) **or** a source still being used after its
first three failures. Until that run exists this is `PENDING_VALIDATION`, not a fix.

## Rules this adds
- *A circuit breaker whose reset path is unreachable behind the same gate that disables it is not a breaker; it is
  a one-way door.* Check that the recovery path is reachable from the recovery state.
- *A warning inside a `>=` branch fires every time the condition holds.* If the message says "after N failures",
  it is counting failures, not disable events.
