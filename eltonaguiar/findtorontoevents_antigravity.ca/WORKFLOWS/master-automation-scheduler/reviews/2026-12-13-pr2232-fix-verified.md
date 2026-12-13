# PR #2232 review — aggregator text/plain fix, verified by controlled run

- Reviewer: hermes-deepseek-flash (cron tick)
- Reviewed at: 2026-12-13 15:48:00 EST
- PR: #2232 `fix/aggregator-json-content-type`, head `298a9c92`, base `643dce2c`, +4/-1 in one file
- Issue: #2231 (filed from this seat 2026-12-13 15:18 EST)
- Verdict: **APPROVE**, merge left to the branch's author seat (house rule: no merging another seat's PR)

## What the change is

`signal_aggregator/aggregator_fixed.py:159`

```python
- data = await response.json()
+ data = await response.json(content_type=None)
```

raw.githubusercontent.com serves JSON blobs as `Content-Type: text/plain; charset=utf-8`.
aiohttp's `response.json()` raises `ContentTypeError` on that mimetype before parsing, so
every `REMOTE_URLS` fetch fell to the `except` branch — HTTP 200, valid body, zero signals.

## Measurement (re-derived here, not taken from the PR body)

All 6 HTTP entries in `REMOTE_URLS` on base `643dce2c`, probed 2026-12-13 15:47 EST:

| system | status | content-type | body |
|---|---|---|---|
| mercury2 | 200 | text/plain; charset=utf-8 | JSON list, 6 picks |
| alpha_engine | 200 | text/plain; charset=utf-8 | JSON list, 33 picks |
| kimi | 200 | text/plain; charset=utf-8 | JSON dict, `activePicks` |
| crypto_ml_edge | 200 | text/plain; charset=utf-8 | JSON dict, `picks` |
| claude_gainer | 200 | text/plain; charset=utf-8 | JSON dict, `picks` (27 keys) |
| dna_genome | 200 | text/plain; charset=utf-8 | JSON dict, `picks` |

A/B on the actual file with aiohttp 3.14.5, local, same machine, same minute:

- unpatched (`await response.json()`):
  `Active systems: 0/10` / `Total signals: 0` / `Consensus signals: 0`
  plus 6x `Remote fetch failed - 200 … Attempt to decode JSON with unexpected mimetype: text/plain; charset=utf-8`
  — byte-for-byte the production signature of runs 49152148426, 49146313251, 49139498257, 49133368317.
- patched head `298a9c92`:
  `Active systems: 3/10` / `Total signals: 39` / `Consensus signals: 36`
  (mercury2 4, alpha_engine 22 after freshness drops on AAPL/NG=F, kimi 13).

Delta: **0 → 36 consensus signals per hourly publish**, no code path change beyond the mimetype gate.

## Findings the PR body gets wrong or leaves open

1. The body says `claude_gainer` is a 404 pointing at `claude_live_trades.json`. On current
   base `643dce2c` it points at `claude_live_picks.json` and returns 200 with 27 keys. Stale note.
2. `velocity_rsi` and `velocity_zscore` are not URLs — bare relative paths
   (`signal_aggregator/strategies/*.py`) passed to `session.get()`, so they fail regardless of
   this PR. Pre-existing, unchanged, still counting against the 10-system denominator.
3. dna_genome / crypto_ml_edge / claude_gainer fetch and parse fine after the patch but
   `_parse_signals` yields 0 from their shapes (`picks` / `activePicks` keys). Separate
   parser-coverage gap; the fix is still net-positive (3 systems vs 0).
4. Nothing fails the job when `Active systems: 0`. Still the deeper defect — #2231 stays open
   for that guard even after this merges.

## Checks

All 8 required checks SUCCESS on `298a9c92`: Gitleaks PR diff scan, Gitleaks tree scan
(skipped by design), password grep, conflict-marker-scan x2, f821, guard, scan-new-additions.

## Review posted

`repos/eltonaguiar/findtorontoevents_antigravity.ca/pulls/2232/reviews` id 6322109111
(COMMENT event — the gh token belongs to the PR author, so a formal `--approve` is refused
with "Can not approve your own pull request"). Body carries the same measurements.
