# Tick T375 - badge batch 70 (8 rows adjudicated: 7 GREEN_VERIFIED, 1 SILENT_FAILURE)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 23:54 EST (2026-12-26 04:54Z)
- Method: GitHub REST API healthy this tick (core 4633 remaining), so each run id was resolved from that workflow's OWN `gh run list --workflow <file> --branch main` and each log read with `gh run view <id> --log`. Every quoted line below is timestamped runtime output (the `job<TAB>step<TAB>` prefix stripped); ANSI-coloured echoed `run:` blocks were rejected. No subagent reports were used.
- Rows continue the alphabetical walk after kimi-feb172026-live (batch 69): kimi-goldmine-collector, live-cache-header-guard, live_tracker, live_trading_canada, low-score-tracker, luxalgo-signals, market_beating, master-automation-scheduler. The `disabled/*` scheduled files that sort next are deliberately deferred (a disabled workflow cannot run).
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; SILENT_FAILURE = green run that swallows a real error in a live path; BY_DESIGN = the workflow cannot run by construction; FAILURE_VISIBLE = the badge is red and the log says why.

## Verdicts

### 1. kimi-goldmine-collector - run 51895363906 (schedule, success, 2026-12-26T04:15Z) - GREEN_VERIFIED
```
2026-12-26T04:17:18.3937198Z Saved snapshot with 0 picks
2026-12-26T04:17:18.9308108Z [main fc8f23ac30c] Update goldmine data - 2026-12-26 04:17 UTC [skip ci]
2026-12-26T04:17:23.5903388Z Push failed on attempt 1 (ref-lock race), extended backoff 11s...
2026-12-26T04:17:38.3224705Z Pushed successfully on attempt 2
```
Notes: collector produced its snapshot (0 picks this cycle is an outcome, not an error), committed it, and pushed on attempt 2. The workflow's own guard fails the job if all 3 push attempts fail, so attempt-2 success is a verified terminal state, not a swallowed retry.

### 2. live-cache-header-guard - run 51873677351 (schedule, success, 2026-12-26T00:53Z) - GREEN_VERIFIED
```
2026-12-26T00:54:03.6933215Z 21 passed in 0.36s
2026-12-26T00:54:09.6977640Z 200  2592000s  https://findtorontoevents.ca/next/_next/static/chunks/cd9d6741b3ff3a25.css
2026-12-26T00:54:09.6990700Z 200      300s  https://tdotevent.ca/fc/api/crypto_picks_api.php
2026-12-26T00:54:10.8062795Z Artifact live-cache-header-guard has been successfully uploaded! Final size is 1013 bytes. Artifact ID is 17882429627
```
Notes: the guard's 21 tests passed and the probes returned measurable HTTP 200 responses with the expected cached (2592000s/static) vs un-cached (300s/api) TTL split. Its script exits non-zero on unmeasurable probes (DNS/TLS/timeout/non-200) and on property violations, so a green badge here means the split was actually observed, not assumed. Evidence artifact uploaded.

### 3. live_tracker - run 51896600028 (schedule, success, 2026-12-26T04:26Z) - GREEN_VERIFIED
```
2026-12-26T04:27:44.0925322Z INFO:live_picks_tracker:Registered pick: ml_enhanced_BNBUSDT_15m_B_lightgbm::BNBUSDT::2026-07-11 (BNBUSDT BUY)
2026-12-26T04:27:59.6670667Z Pushed successfully on attempt 2
2026-12-26T04:28:00.8045333Z [gh-pages 0adaa16] deploy: 874e487396bb5e68f9d4f9c7c533fdcdbcb98ae0
2026-12-26T04:28:02.0177298Z [INFO] Action successfully completed
```
Notes: hourly. Registered the live picks, committed the update, pushed on attempt 2, and the gh-pages deploy action completed successfully (dashboard updated).

### 4. live_trading_canada - run 51895589347 (schedule, success, 2026-12-26T04:17Z) - GREEN_VERIFIED
```
2026-12-26T04:18:21.8673226Z 2026-12-26 04:18:21,867 - __main__ - INFO - SIGNAL: SHORT ETH-USD - Order book imbalance -36.96% (selling pressure)
2026-12-26T04:18:22.3915778Z 2026-12-26 04:18:22,391 - __main__ - INFO - Total Trades: 0
2026-12-26T04:18:22.3916388Z 2026-12-26 04:18:22,391 - __main__ - INFO - Total P&L: $+0.00
2026-12-26T04:18:23.3236657Z Artifact trading-results-51895589347-COINBASE has been successfully uploaded! Final size is 1648 bytes. Artifact ID is 17891711975
```
Notes: 6 signals evaluated, results saved and the artifact uploaded. 0 trades is by design on a schedule run: `DRY_RUN` defaults to `true` when there are no workflow inputs (`DRY_RUN: ${{ github.event.inputs.dry_run || 'true' }}`), so the bot cannot place real orders from cron. No error was masked.

### 5. low-score-tracker - run 51895900557 (schedule, success, 2026-12-26T04:20Z) - GREEN_VERIFIED
```
2026-12-26T04:21:07.6765112Z 2026-12-26T04:21:07 [INFO] Total active picks: 12
2026-12-26T04:21:07.6832247Z 2026-12-26T04:21:07 [INFO] Saved tracking data to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/low_score_tracking.json (168 ...
2026-12-26T04:21:07.7001587Z Total active picks: 12
2026-12-26T04:21:07.7002059Z Total missed PnL: +2.47%
2026-12-26T04:21:14.0304620Z Pushed 0c9fe5e4f on index-only attempt 1
```
Notes: hourly. Tracked 12 active picks, wrote the tracking JSON, and pushed on attempt 1. The step's `curl ... || echo "::warning::..."` fetch guard for dashboard_payload.json did NOT emit its warning this run, so the payload fetch succeeded.

### 6. luxalgo-signals - run 51898216425 (schedule, success, 2026-12-26T04:42Z) - GREEN_VERIFIED
```
2026-12-26T04:43:30.0557891Z 2026-12-26 04:43:30,055 [INFO] Generated 16 new picks from 16 symbols
2026-12-26T04:44:19.8851891Z 2026-12-26 04:44:19,885 [INFO] NEW PICK: BUY SOLUSDT @ 59.770000
2026-12-26T04:44:21.8257250Z [main fc6da606] LuxAlgo signals: 2026-12-26T04:44 [skip ci]
2026-12-26T04:44:31.2167661Z Pushed successfully on attempt 1
```
Notes: hourly. Generated 16 picks across 16 symbols (duplicates skipped as already active), committed and pushed on attempt 1. Its push loop fails the job if `pushed != 1`, so the green badge is backed by a terminal success line.

### 7. market_beating - run 51898929876 (schedule, success, 2026-12-26T04:49Z) - GREEN_VERIFIED
```
2026-12-26T04:51:31.3404222Z 2026-12-26 04:51:31,340 - signal_tracker - WARNING - 🚫 Disabling BTC-USD: accuracy 50.0% too low
2026-12-26T04:51:37.8064509Z Pushed successfully on attempt 1
2026-12-26T04:51:37.8200856Z       MARKET BEATING CYCLE COMPLETE
2026-12-26T04:51:37.8398138Z  Building database: 409 signals tracked
```
Notes: 2-hourly. The cycle completed, the signals database was rebuilt with 409 tracked signals, and the update pushed on attempt 1. The "Disabling <symbol>: accuracy too low" warnings are the tracker's own quality guard demoting weak symbols - a designed outcome, not a masked error.

### 8. master-automation-scheduler - run 51895622324 (schedule, success, 2026-12-26T04:17Z) - SILENT_FAILURE
```
2026-12-26T04:19:12.6983569Z WARNING:picks_router:No webhook configured for channel: incubator
2026-12-26T04:19:12.6984202Z INFO:picks_router:Batch send complete: {'master_picks': 0, 'freshpicks': 0, 'incubator': 0, 'sandbox': 0, 'failed': 73}
2026-12-26T04:19:12.7005272Z Consensus signals: 70
2026-12-26T04:19:12.7005761Z Signals routed: {'master_picks': 0, 'freshpicks': 0, 'incubator': 0, 'sandbox': 0, 'failed': 73}
2026-12-26T04:19:26.7536184Z Pushed successfully on attempt 2
```
Notes: hourly. The hourly data push itself succeeded (attempt 2), but the signal-routing step delivered ZERO of 73 signals: every channel reported 0 with `failed: 73`, and the only diagnostic is a WARNING ("No webhook configured for channel"). `send_batch` returns counts instead of raising, and the wrapping script only exits non-zero on an aggregation exception, so the job stays green while the entire routed output is dropped. Follow-up candidate: fail (or alert) when `failed` equals the batch size, and surface the missing webhook as an error rather than a warning.

## Summary

- 8 rows: 7 GREEN_VERIFIED, 1 SILENT_FAILURE, 0 BY_DESIGN, 0 FAILURE_VISIBLE.
- Finding: master-automation-scheduler drops all routed signals (0/73) on missing webhooks while green.
- Caveats recorded (not failures): live_trading_canada trades 0 by DRY_RUN default; kimi-goldmine-collector's snapshot had 0 picks; market_beating disabled several low-accuracy symbols by design.
