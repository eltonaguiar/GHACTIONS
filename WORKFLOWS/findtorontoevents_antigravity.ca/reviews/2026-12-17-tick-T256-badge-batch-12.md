# Badge-only backlog batch (8 rows) - 2026-12-17 tick T256

Each row was a scheduled workflow carrying a green run badge. Verdicts below cite a run id and
verbatim timestamped runtime lines from that workflow's OWN runs endpoint (findtorontoevents_antigravity.ca).
Only runtime output lines are cited; source-echoed script lines (ANSI `\x1b[36;1m`-prefixed) are rejected.

## VERIFIED (run did its job, real runtime evidence)

### 2hour-challenge - run 49794597000 - GREEN_VERIFIED
- `2026-12-16T14:19:01.2325975Z 🏆 FINAL RESULTS - 2 HOUR CHALLENGE`
- `2026-12-16T14:19:01.2326469Z 🥇 WINNER: VWAP_Scalping_AAPL`
- `2026-12-16T14:19:01.2326678Z Final P&L: $30.36 (+0.30%)`
- `2026-12-16T14:19:01.2326871Z Total Trades: 4`
- `2026-12-16T14:19:01.2327046Z Final Capital: $10060.73`
- `2026-12-16T14:19:01.2329325Z ✅ Results saved to REAL_CHALLENGE_RESULTS.json and REAL_CHALLENGE_FINAL.md`
- `2026-12-16T14:19:29.1796135Z Pushed successfully on attempt 2`
- Ran a full 2-hour live challenge on real data (4 strategies), produced a winner with real trades,
  saved results and pushed (after a rebase + retry). VERIFIED.

### Alpha Engine  Daily Picks - run 49918940050 - GREEN_VERIFIED
- `2026-12-16T22:19:09.9338987Z Universe: default | Top-K: 20 | Mode: picks`
- `2026-12-16T22:20:21.2773370Z Picks: 19  |  Regime: risk_off`
- `2026-12-16T22:20:21.2775599Z Picks JSON saved to: alpha_engine/output/latest_picks.json`
- `2026-12-16T22:20:44.5998723Z Upload complete`
- `2026-12-16T22:20:46.5705281Z Live:      https://findtorontoevents.ca/findstocks/alpha/latest_picks.json`
- Generated 19 picks across 37 loaded tickers, saved JSON and deployed to the live site.
- Note: ~dozens of `yfinance: HTTP Error 401 ... Invalid Crumb` lines appeared but did not block
  the run (price_loader reported `Loaded price data for 37/37 tickers`). Cosmetic data-source noise.

### ALPHA ENGINE - Live Autonomous Scanner - run 49975813474 - GREEN_VERIFIED
- `2026-12-17T04:28:50.1770383Z Signals Generated: 1`
- `2026-12-17T04:52:07.9425901Z Signal throttle: cycle_periodogram_timing hit 5 limit`
- `2026-12-17T05:08:55.1265363Z Velocity:        15.17 picks/day`
- `2026-12-17T05:23:50.1432010Z SYNC COMPLETE`
- `2026-12-17T05:23:50.1432504Z Active picks inserted:  552`
- `2026-12-17T05:23:50.1434491Z TOTAL NEW PICKS:        6187`
- `2026-12-17T05:23:50.1434071Z Errors:                 0`
- `2026-12-17T05:25:38.3027287Z Active picks:    7`
- Full autonomous cycle: intel snapshot, scanner, ML training, and a MySQL full-pick sync
  (552 active + 49 closed inserted, 5532 closed updated, 6187 total, Errors: 0). VERIFIED.
- Observation: many per-strategy `ERROR:` lines (DataFrame truth-value ambiguous, `'dict' object has
  no attribute 'columns'`, missing positional args) are caught per-strategy exceptions - the cycle
  completed and synced successfully, but each is a latent strategy bug worth owner attention.

### ALPHA ENGINE - Quant Stack (KAMA + ATR + Regime) - run 49991806006 - GREEN_VERIFIED
- `2026-12-17T06:26:16.0050631Z [quant-stack-gate] 3 strategies registered: ['kama_atr_trend', 'kama_mean_reversion', 'kama_regime_adaptive']`
- `2026-12-17T06:26:16.0051218Z [quant-stack-gate] OK: scanner.py merges all 3 quant-stack strategies into the full-cycle strategy set`
- Wiring gate confirmed all 3 quant-stack strategies are registered and merged into the scanner's
  full-cycle set. Short by design (gate check). VERIFIED.

### ALPHA ENGINE - Trend Catcher (4H Adaptive) - run 49973991296 - GREEN_VERIFIED
- `2026-12-17T04:14:56.8958619Z [supertrend_pullback_4h] No signals`
- `2026-12-17T04:14:56.8958997Z [ema_stack_momentum_4h] No signals`
- `2026-12-17T04:14:56.8959413Z [donchian_trend_rider_4h] No signals`
- `2026-12-17T04:14:56.8959697Z [keltner_trend_squeeze_4h] No signals`
- All 4 trend strategies scanned and produced no signals this cycle - a legit market outcome.
- (`$RNDR-USD: No data found, symbol may be delisted` - one symbol has no data; harmless.)

### Alpha  Verify Predictions - run 49991217524 - GREEN_VERIFIED
- `2026-12-17T06:22:01.0557139Z hub-vintage-guard: OK local hub 2026-12-14T12:42:08.702700+00:00 >= origin/main 2026-12-14T12:42:08.702700+00:00`
- `2026-12-17T06:22:01.1254077Z source-reversion-guard: OK no protected source path is stale vs origin/main`
- `2026-12-17T06:22:02.3475071Z Pushed successfully on attempt 1`
- Verification ran, both guards passed, pushed on first attempt. VERIFIED.

### Alpha Engine - Weekly Validation Suite - run 49230723960 - GREEN_VERIFIED
- `2026-12-14T06:55:52.4819244Z [risk_metrics] Loaded 2252 closed picks from closed_picks.json (fallback)`
- `2026-12-14T06:55:52.4820719Z [risk_metrics] IC data saved to .../precision_recall_report.json`
- `2026-12-14T06:55:52.4825917Z Realistic Sharpe      : -0.1798  (net of fees)`
- `2026-12-14T06:55:53.2968041Z Verdict               : UNSTABLE: < 60% of windows pass -- performance is not consistent`
- `2026-12-14T06:55:58.8803894Z Pushed successfully on attempt 1`
- Computed risk metrics, IC, and 30-day rolling walk-forward on 2252/5729 closed picks and pushed.
  The workflow did its job; its own output flags the strategy cohort as UNSTABLE with negative
  realized Sharpe and `IC predictive? NO` - a signal-quality finding for the owner, not a workflow break.

### anti-overfit-gate - run 49986036851 - GREEN_VERIFIED (cron is report-only by design)
- `2026-12-17T05:45:47.1500432Z 21 passed, 1 skipped in 0.70s`
- `2026-12-17T05:45:48.4972642Z ANTI-OVERFIT GATE -- BLOCKING`
- `2026-12-17T05:45:48.4974606Z [FAIL] kimi_riseoftheclaw  (n=1779)`
- `2026-12-17T05:45:48.4986135Z RESULT: FAIL`
- The gate script printed RESULT: FAIL for 5 strategies (kimi_riseoftheclaw n=1779, luxalgo_filters
  n=1040, ml_bg_system_f n=211, alpha_engine n=198, battleground n=108) with PBO NOT EVALUABLE
  (no peer matrix). This is EXPECTED on the cron path: `anti-overfit-gate.yml` runs the gate
  report-only on schedule (`|| echo "::warning..."`), and only fails the job on an explicit
  `workflow_dispatch blocking=1`. So the green badge is correct for cron, and the FAIL cohort is a
  known pre-existing red set. Not a defect; the blocking enforcement lives on the dispatch path.

## Notes / minor observations
- No hard step failures in this batch; all 8 runs concluded success and did real core work.
- GitHub advisory noise appears in push steps (vulnerabilities) - not a workflow defect.
- Recurring Binance HTTP 451 geo-blocks and yfinance 401 crumb errors appear in several alpha-engine
  runs but never fail them; they are data-source restrictions, not workflow breaks.
- T251 defects (sec-edgar-fetch jq path, refresh-creator masked 500) remain open and were not re-reviewed here.
