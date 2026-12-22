# momentum-scanner — 2026-12-22 log review (promoted from PROVISIONAL_GREEN to GREEN_VERIFIED)

**Verdict: GREEN_VERIFIED**

**Run:** 51013718221 (event: schedule, attempt 1, run_number 1283, created 2026-12-22T08:43:39Z, completed 2026-12-22T08:46:12Z, conclusion: success, head `a11bcb2628`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 11:26 EST (2026-12-22T11:26:00Z)

## Cited log lines (run 51013718221)

```
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5165938Z   Found 144 USDT pairs with >$1M volume
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5172291Z   Scanning 39 momentum symbols...
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5186457Z   TOTAL: 22 momentum picks from 39 new symbols
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5187193Z Saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/genome/data/momentum_scalp_picks.json
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:42.4312583Z   TRACKED LIVE PICKS GENERATOR
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:42.4326572Z   TOTAL: 15 picks from 5 strategies
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:42.4327299Z Saved 15 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/genome/data/tracked_live_picks.json
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.3933585Z   Results: TP=0 SL=0 Expired=0 Pending=22
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.3935570Z   Results: TP=0 SL=0 Expired=0 Pending=15
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.8506152Z [main 5f5cc25e] Momentum scan + outcome check: 2026-12-22 08:46 UTC [skip ci]
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:02.8506605Z  5 files changed, 708 insertions(+), 712 deletions(-)
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:10.3508769Z    7c06563e7..25fb0fd84  HEAD -> main
momentum-scan	UNKNOWN STEP	2026-12-22T08:46:10.3511080Z Pushed successfully on attempt 1
```

## Side effect on main (commit `25fb0fd84`)

- `genome/data/momentum_scalp_picks.json`: `generated_at` 2026-12-22T08:44:36.838864+00:00, `symbols_scanned` 39, `new_symbols_found` 29, `bounce_candidates` 10, `picks_generated` 22, `picks` length 22 (first pick BMTUSDT LONG entry 0.02005 TP 0.022393 SL 0.018293, strategy genesis_momentum_blend).
- `genome/data/tracked_live_picks.json`: `generated_at` 2026-12-22T08:45:21.842206+00:00, `num_picks` 15, `symbols_scanned` 21, `strategies_run` 5, `picks` length 15 (first pick BNBUSDT LONG entry 443.1 TP 449.98571429 SL 437.93571429).
- Outcome check: Momentum Scalp Picks `TP=0 SL=0 Expired=0 Pending=22`; Tracked Live Picks `TP=0 SL=0 Expired=0 Pending=15`.
- Commit: `[main 5f5cc25e] Momentum scan + outcome check: 2026-12-22 08:46 UTC [skip ci]`, `5 files changed, 708 insertions(+), 712 deletions(-)`, pushed `7c06563e7..25fb0fd84` on attempt 1.

## Warnings

```
momentum-scan	UNKNOWN STEP	2026-12-22T08:45:21.5180424Z     [WARN] https://data-api.binance.vision kline fetch failed for 币安人生USDT: 'ascii' codec can't encode characters in position 26-29: ordinal not in range(128)
```

The same error is printed for `https://api.binance.com`, `https://api1.binance.com`, `https://api3.binance.com` and `https://api.binance.us` (5 lines total). Binance lists a symbol with Chinese characters (币安人生USDT); the fetch layer cannot encode it, so that one symbol is skipped. The tracked-picks run still fetched 21/21 symbols and the primary endpoint fallback (`https://data-api.binance.vision`) worked.

## Whole-log scan

`gh run view 51013718221 --log` = 673 lines. Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error`: 5 lines (the 5 WARN lines above).

## Method

Run id from `/actions/workflows/momentum-scanner.yml/runs?branch=main`; every cited line is an exact substring of `gh run view 51013718221 --log`; main-side values read from `https://raw.githubusercontent.com/eltonaguiar/findtorontoevents_antigravity.ca/main/genome/data/momentum_scalp_picks.json` and `.../genome/data/tracked_live_picks.json`; stored workflow.yml refreshed from origin/main.
