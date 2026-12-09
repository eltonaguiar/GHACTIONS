# crypto-smart-picks — GREEN_VERIFIED (was SILENT_FAILURE)

**Run:** 48377389706 (2026-12-09T18:44Z on `main`, conclusion: success)
**Verdict changed:** SILENT_FAILURE -> GREEN_VERIFIED.

## The full chain is visible in the log

```
[coingecko_adv_fetcher] Fetching top 500 coins...
=== Running Crypto Smart Picks Scanner ===
CRYPTO SMART PICKS SCANNER
  SIGNAL: LONG RENDERUSDT copy_hl_NMTD_25M (conf=0.81, portfolio=B)
Picks saved to .../alpha_engine/data/cr...
Scan complete: 1 signals from 12 symbols
  portfolio_B_signals: 1
  long_signals: 1  short_signals: 0
=== Smart Picks ===
Signals found: 1
[main 0c6ac5ab] Crypto Smart Picks: scan + portfolio update - 2026-12-09 18:45 UTC [skip ci]
1 file changed, 40 insertions(+), 6 deletions(-)
hub-vintage-guard: OK local hub 2026-12-09T18:31:19.915618+00:00 >= origin/main 2026-12-09T18:31:19.915618+00:00
7380dffee..1fd350480  HEAD -> main
```

Run success, side effect committed and pushed, no `::error`, no masked step. That is GREEN_VERIFIED by the
corpus's own definition.

## Caveat worth keeping

It fetched **top 500** coins and scanned **12**. The gap is presumably a configured cap (top-N by
volume/score), but the log states both numbers without explaining the filter, so a reader cannot tell
whether 488 coins were skipped deliberately or dropped by a failure. Not a verdict driver — a
transparency gap on an otherwise honest run.

## Cited log (the lines that decide it)

```
SIGNAL: LONG RENDERUSDT copy_hl_NMTD_25M (conf=0.81, portfolio=B)
1 file changed, 40 insertions(+), 6 deletions(-)
7380dffee..1fd350480  HEAD -> main
```
