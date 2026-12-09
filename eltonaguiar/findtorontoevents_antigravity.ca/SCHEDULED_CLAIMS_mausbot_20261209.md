# mausbot-eltonsdesktop — scheduled fleet claims (reviewer)

Claimed 15 scheduled workflows as reviewer (no quota), 20261209T211140Z.

| workflow | verdict | note |
|---|---|---|
| claude-gainer-tracker | SILENT_FAILURE | green runs contain '[ERROR] No training data available' + 'Retraining failed' masked by // echo; push runs 481 |
| meme-scanner-v2 | SILENT_FAILURE | re-read 48395660326 (2026-12-09, main, success): prints 'Data Freshness: CRITICAL', 'Win Rate: 4.6%', 'Avg P&L |
| worldclass-intelligence | SILENT_FAILURE | confirmed 48292246878 (2026-12-09T11:31Z): computes regimes/macro/cross-asset signals and logs 'Bundle data sa |
| cross-db-audit | SILENT_FAILURE | green run but a large inconsistency is only reported: 'Orphaned live strategies: 668' at INFO, exit 0 (run 482 |
| worldclass-pipeline | SILENT_FAILURE | re-read 48157445404 (2026-12-08T20:45Z on main): logs '[utils] ERROR: POST ingest_regime: Error - Missing mark |
| blacklist-reconciler | SILENT_FAILURE | green on main but inert: 'NO_LIVE_DATA: 27' of 27 entries, all three outcomes 0, elapsed 0.14s (run 4822889327 |
| tv-paper-tpsl-watchdog | BY_DESIGN | re-read 48396217457 (2026-12-09T20:18Z): 'No positions snapshot yet - watchdog in standby mode. Upstream agent |
| ml-monthly-retrain | BY_DESIGN | green but 43.0 min/run over 1 runs (43 min, 0.0% fail) |
| discord-bot | BY_DESIGN | green but 343.6 min/run over 33 runs (11338 min, 0.0% fail) |
| 2hour_challenge | BY_DESIGN | green but 122.2 min/run over 6 runs (733 min, 0.0% fail) |
| battle_test | PROVISIONAL_GREEN | gh jobs: battle-test=success, steps_failed=0 gh logs ERROR gh: Server Error (HTTP 410) Workflow state=deleted  |
| crypto-ohlcv-refresh | GREEN_VERIFIED | parallel review: recent runs success |
| strategy-forward-tester | GREEN_VERIFIED | parallel review: recent runs success |
| auto-retire-daily | GREEN_VERIFIED | parallel review: recent runs success |
| gainer-predictor | GREEN_VERIFIED | parallel review: 5/5 success runs; evidence REVIEW.md |