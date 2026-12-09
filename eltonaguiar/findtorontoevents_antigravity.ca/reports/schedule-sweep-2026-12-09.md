# Schedule sweep — mechanical log scan (2026-12-09)

Scope: 348 schedule-event workflows, 348 recurring (crons>0), 154 high-run (>=50), 9 long-run (avg >=30 min/run), 32 heavy (>=1000 min total). Swept union: 365.

Method: scan retained gzip logs for failure signatures. **Counts only** — no raw log lines are published. No GitHub API calls. A clean scan is *not* a review; it means no signature matched inside the logs we hold.

## Severity

| Severity | Count | Meaning |
|---|---|---|
| FAIL | 19 | Traceback / import error in log |
| SUSPECT | 137 | failed step, 404 or DB error |
| CONDITION | 62 | rate-limit / auth / timeout / permission |
| CLEAN_IN_WINDOW | 141 | no signature matched in held logs |
| UNVERIFIED | 6 | no log retained |

## Signature totals

| Signature | Hits |
|---|---|
| http_401_403 | 12203 |
| http_404 | 7847 |
| timeout | 4722 |
| rate_limited | 760 |
| file_not_found | 670 |
| failed_step | 208 |
| db_error | 101 |
| permission | 93 |
| traceback | 87 |
| module_not_found | 65 |

## Priority worklist (FAIL/SUSPECT first, then by runs)

| Severity | Workflow | Event | Q | Runs | Fail% | Logs | Top signatures |
|---|---|---|---|---|---|---|---|
| FAIL | `meme-scanner-v2` | schedule | Q2 | 1174 | 0.0 | 36 | traceback:3 |
| FAIL | `copy-trader-intelligence` | schedule | Q2 | 252 | 2.13 | 25 | http_404:31, http_401_403:24, timeout:19 |
| FAIL | `master-automation-scheduler` | schedule | Q2 | 249 | 3.17 | 57 | http_404:50, module_not_found:25, failed_step:1 |
| FAIL | `mysql-trading-sync` | schedule | Q2 | 191 | 0.0 | 24 | http_404:799, module_not_found:17 |
| FAIL | `alpha-engine-live` | schedule | Q2 | 106 | 0.0 | 14 | timeout:162, http_404:80, http_401_403:45 |
| FAIL | `backfill` | schedule | Q1 | 106 | 15.62 | 19 | http_404:12, timeout:5, db_error:3 |
| FAIL | `validation-gates` | pull_request | Q4 | 81 | 0.0 | 41 | timeout:236, file_not_found:2, http_404:2 |
| FAIL | `audit-dashboard` | schedule | Q3 | 76 | 27.27 | 9 | timeout:532, http_404:90, http_401_403:35 |
| FAIL | `fx-cost-overlap` | schedule | Q4 | 36 | 0.0 | 6 | http_401_403:3, module_not_found:2 |
| FAIL | `audit3-ledger` | schedule | Q4 | 32 | 0.0 | 6 | timeout:6, http_404:4, module_not_found:4 |
| FAIL | `strategy-exploration` | schedule | Q4 | 20 | 0.0 | 8 | timeout:16, http_404:6, failed_step:5 |
| FAIL | `forward-ledger-sync` | schedule | Q4 | 14 | 0.0 | 3 | module_not_found:1 |
| FAIL | `worldclass-pipeline` | schedule | Q4 | 11 | 0.0 | 57 | http_401_403:42, traceback:14, db_error:14 |
| FAIL | `ab_analysis` | schedule | Q4 | 10 | 0.0 | 5 | traceback:4, db_error:4 |
| FAIL | `hyro-bridge-regen` | schedule | Q4 | 8 | 0.0 | 3 | module_not_found:1, file_not_found:1 |
| FAIL | `worldclass-intelligence` | schedule | Q4 | 8 | 0.0 | 8 | http_401_403:12, traceback:2, module_not_found:2 |
| FAIL | `ai-model-portfolios-daily` | schedule | Q4 | 6 | 0.0 | 4 | http_404:8, http_401_403:6, traceback:2 |
| FAIL | `monthly-calibrator-refit` | schedule | Q4 | 1 | 0.0 | 2 | traceback:1, file_not_found:1 |
| FAIL | `poc-picks-checkpoint` | schedule | Q? | 0 | None | 2 | traceback:1, module_not_found:1 |
| SUSPECT | `ci-tests` | pull_request | Q1 | 849 | 60.73 | 60 | timeout:1106, http_401_403:990, http_404:612 |
| SUSPECT | `workflow-lint` | pull_request | Q1 | 808 | 15.35 | 40 | timeout:28, failed_step:7 |
| SUSPECT | `secret-scan` | schedule | Q2 | 677 | 0.38 | 72 | timeout:122, rate_limited:42, http_404:40 |
| SUSPECT | `torontoevent-deploy-riseoftheclaw` | schedule | Q2 | 641 | 0.0 | 35 | http_401_403:193, http_404:146, timeout:69 |
| SUSPECT | `panel-filename-guard` | pull_request | Q2 | 512 | 4.52 | 39 | failed_step:1 |
| SUSPECT | `multi-asset-scanner` | schedule | Q2 | 395 | 0.0 | 27 | http_404:50, failed_step:25, http_401_403:2 |
| SUSPECT | `deploy-riseoftheclaw` | schedule | Q2 | 393 | 1.08 | 32 | http_401_403:261, http_404:217, timeout:31 |
| SUSPECT | `regime-terminal` | schedule | Q2 | 389 | 9.38 | 34 | http_401_403:26, timeout:7, failed_step:7 |
| SUSPECT | `signal-engine` | schedule | Q2 | 388 | 0.0 | 31 | http_401_403:10, http_404:3, timeout:2 |
| SUSPECT | `claudes-test-portfolios` | schedule | Q2 | 386 | 0.0 | 30 | timeout:50, http_404:25, failed_step:1 |
| SUSPECT | `quan-engine-live` | schedule | Q2 | 384 | 8.0 | 34 | http_404:10, http_401_403:9, failed_step:5 |
| SUSPECT | `polymarket-signals` | schedule | Q2 | 380 | 0.0 | 32 | http_404:25, http_401_403:12, timeout:2 |
| SUSPECT | `alpha-gainer-capture` | schedule | Q2 | 379 | 0.0 | 30 | http_401_403:2, http_404:1 |
| SUSPECT | `claude-gainer-short-term` | schedule | Q2 | 379 | 0.0 | 32 | http_404:1 |
| SUSPECT | `actions-failure-guardian` | schedule | Q2 | 378 | 0.0 | 31 | timeout:32, http_404:20, http_401_403:12 |
| SUSPECT | `claude-gainer-ml-live` | schedule | Q2 | 378 | 0.0 | 30 | http_404:27 |
| SUSPECT | `now-scanner` | schedule | Q2 | 378 | 0.0 | 32 | timeout:83, rate_limited:30, http_404:27 |
| SUSPECT | `crypto-intraday-sim` | schedule | Q2 | 377 | 3.26 | 31 | timeout:33, file_not_found:27, failed_step:4 |
| SUSPECT | `gainer-predictor` | schedule | Q2 | 374 | 0.0 | 37 | http_404:2, timeout:2 |
| SUSPECT | `verification-tests` | pull_request | Q2 | 371 | 0.51 | 30 | failed_step:4 |
| SUSPECT | `db-freshness-guardian` | schedule | Q1 | 250 | 11.32 | 23 | failed_step:9 |
| SUSPECT | `analyst-tracker` | schedule | Q2 | 241 | 0.0 | 58 | http_401_403:769, http_404:10 |
| SUSPECT | `deploy-battleground-ftp` | schedule | Q2 | 228 | 0.0 | 26 | timeout:144, http_404:4 |
| SUSPECT | `qa-market-validation` | schedule | Q1 | 222 | 11.11 | 27 | timeout:28, failed_step:4 |
| SUSPECT | `audit-drift-telemetry` | schedule | Q2 | 215 | 0.0 | 27 | http_404:38, timeout:19, failed_step:1 |
| SUSPECT | `torontoevent-backtest-and-deploy` | schedule | Q2 | 207 | 0.0 | 73 | http_404:68, timeout:4 |
| SUSPECT | `alpha-engine-fast` | schedule | Q2 | 206 | 0.0 | 24 | timeout:176, http_401_403:87, file_not_found:18 |
| SUSPECT | `signal-recorder` | schedule | Q2 | 202 | 0.0 | 23 | http_404:22, failed_step:2, http_401_403:2 |
| SUSPECT | `baby-strat-forward-paper` | schedule | Q2 | 199 | 0.0 | 25 | rate_limited:36, http_401_403:24, http_404:3 |
| SUSPECT | `coinglass-scanner` | schedule | Q2 | 197 | 2.08 | 23 | http_401_403:46, http_404:17, rate_limited:3 |
| SUSPECT | `outcome-resolver` | schedule | Q2 | 197 | 0.0 | 24 | http_404:32, db_error:18, timeout:16 |
| SUSPECT | `portfolio-trackers` | schedule | Q2 | 195 | 4.17 | 25 | timeout:6, failed_step:4 |
| SUSPECT | `forward-tracking-v2` | schedule | Q2 | 194 | 0.0 | 23 | http_404:55, http_401_403:14 |
| SUSPECT | `obi-snapshot` | schedule | Q2 | 194 | 0.0 | 24 | timeout:4, failed_step:1 |
| SUSPECT | `momentum-tracker` | schedule | Q2 | 193 | 0.0 | 24 | http_401_403:3, failed_step:1 |
| SUSPECT | `darwin-evolution` | schedule | Q2 | 192 | 0.0 | 24 | http_401_403:59, timeout:52, http_404:37 |
| SUSPECT | `mega-mutation-tracker` | schedule | Q2 | 192 | 0.0 | 23 | rate_limited:15, http_401_403:4, http_404:2 |
| SUSPECT | `signal-integrator` | schedule | Q2 | 192 | 0.0 | 23 | timeout:48, http_404:16, rate_limited:16 |
| SUSPECT | `skyrocket-detector` | schedule | Q2 | 192 | 0.0 | 20 | timeout:47, http_404:27, rate_limited:17 |
| SUSPECT | `smart-picks-tracker` | schedule | Q2 | 192 | 0.0 | 23 | timeout:4, failed_step:1 |
| SUSPECT | `strategy-funnel-hourly` | schedule | Q2 | 192 | 0.0 | 23 | timeout:48, rate_limited:19, http_404:16 |
| SUSPECT | `mercury2-scan` | schedule | Q2 | 191 | 0.0 | 24 | http_404:19, http_401_403:6 |
| SUSPECT | `picks-now-live-pnl` | schedule | Q2 | 191 | 0.0 | 23 | http_404:1 |
| SUSPECT | `test-portfolios` | schedule | Q2 | 190 | 0.0 | 21 | http_404:16, timeout:8, failed_step:2 |
| SUSPECT | `kimi-feb172026-live` | schedule | Q2 | 151 | 0.0 | 41 | rate_limited:10, http_404:2 |
| SUSPECT | `enhanced-ml-crypto` | schedule | Q2 | 139 | 0.0 | 15 | http_401_403:26, http_404:3, rate_limited:1 |
| SUSPECT | `kimi-goldmine-collector` | schedule | Q2 | 120 | 0.0 | 19 | timeout:145, http_404:26, rate_limited:14 |
| SUSPECT | `strategy-hub-db-publish` | schedule | Q2 | 119 | 0.0 | 23 | http_401_403:15, http_404:10 |
| SUSPECT | `signal_tracking` | schedule | Q2 | 104 | 0.0 | 17 | timeout:33, http_404:15, rate_limited:11 |
| SUSPECT | `market_beating` | schedule | Q2 | 100 | 0.0 | 17 | timeout:30, rate_limited:12, http_404:11 |
| SUSPECT | `gha-failure-digest` | schedule | Q4 | 99 | 0.0 | 15 | failed_step:36, rate_limited:6, http_401_403:2 |
| SUSPECT | `forward-signal-scanner` | schedule | Q4 | 98 | 0.0 | 15 | http_404:105, timeout:2, http_401_403:1 |
| SUSPECT | `dynamic-alpha-engine` | schedule | Q4 | 97 | 0.0 | 34 | timeout:190, http_401_403:60, http_404:31 |
| SUSPECT | `fc-crypto-pro` | schedule | Q4 | 97 | 0.0 | 15 | http_404:7, http_401_403:7 |
| SUSPECT | `prediction-market-agents` | schedule | Q4 | 97 | 0.0 | 15 | http_404:11, http_401_403:5 |
| SUSPECT | `social-prediction-tracker` | schedule | Q4 | 97 | 0.0 | 15 | http_401_403:1358, http_404:15, timeout:7 |
| SUSPECT | `system-health-check` | schedule | Q4 | 97 | 0.0 | 15 | http_404:6 |
| SUSPECT | `top-gainers-scan` | schedule | Q4 | 84 | 0.0 | 17 | http_404:8, db_error:3 |
| SUSPECT | `walkforward-gate` | pull_request | Q4 | 76 | 0.0 | 24 | timeout:54, rate_limited:19, http_404:16 |
| SUSPECT | `genome-daily-pipeline` | schedule | Q3 | 75 | 13.04 | 49 | http_401_403:7059, http_404:3507, rate_limited:12 |
| SUSPECT | `mutation-lab` | schedule | Q4 | 66 | 0.0 | 122 | timeout:3, failed_step:1 |
| SUSPECT | `claude-gainer-tracker` | schedule | Q4 | 59 | 0.0 | 34 | http_404:12, timeout:12 |
| SUSPECT | `self_optimizing_trading` | schedule | Q3 | 58 | 28.57 | 12 | timeout:24, rate_limited:10, http_404:9 |
| SUSPECT | `dna_strategy_pipeline` | schedule | Q4 | 56 | 0.0 | 86 | http_401_403:623, http_404:371 |
| SUSPECT | `backtest-and-deploy` | schedule | Q4 | 54 | 0.0 | 10 | http_404:23, http_401_403:2, rate_limited:2 |
| SUSPECT | `autonomous_trading` | schedule | Q4 | 53 | 0.0 | 13 | timeout:24, http_404:8, rate_limited:8 |
| SUSPECT | `gha-quality-framework` | schedule | Q3 | 52 | 68.75 | 12 | timeout:61, failed_step:6 |
| SUSPECT | `deploy-vetted-picks` | schedule | Q4 | 49 | 0.0 | 10 | timeout:12, http_404:4, rate_limited:4 |
| SUSPECT | `forward_test` | schedule | Q4 | 49 | 0.0 | 10 | db_error:2, http_401_403:1 |
| SUSPECT | `live_trading` | schedule | Q4 | 49 | 0.0 | 9 | http_404:3 |
| SUSPECT | `live_trading_canada` | schedule | Q4 | 49 | 0.0 | 9 | http_404:2 |
| SUSPECT | `specialized-scanners` | schedule | Q4 | 49 | 0.0 | 10 | http_404:2 |
| SUSPECT | `ueps-pick-runner` | schedule | Q4 | 49 | 0.0 | 10 | timeout:12, http_404:8, rate_limited:5 |
| SUSPECT | `forward-observations-ingest` | schedule | Q4 | 48 | 0.0 | 6 | http_404:2 |
| SUSPECT | `gha-summary-report` | schedule | Q3 | 39 | 36.36 | 9 | timeout:11, failed_step:2 |
| SUSPECT | `mirror-site` | schedule | Q4 | 32 | 0.0 | 6 | http_404:292, timeout:10, rate_limited:4 |
| SUSPECT | `ml-model-autotraining` | schedule | Q4 | 32 | 0.0 | 6 | timeout:6, http_404:2, rate_limited:2 |
| SUSPECT | `feature-signals-hourly` | schedule | Q4 | 24 | 0.0 | 5 | http_404:3 |
| SUSPECT | `forex-agent` | schedule | Q4 | 24 | 0.0 | 6 | http_404:2, http_401_403:1, rate_limited:1 |
| SUSPECT | `picks-now-refresh` | schedule | Q4 | 24 | 0.0 | 5 | http_404:422, timeout:6, failed_step:2 |
| SUSPECT | `backtest-trades-import` | schedule | Q4 | 22 | 0.0 | 3 | timeout:2, db_error:1 |
| SUSPECT | `db-sync-to-mirror` | schedule | Q4 | 19 | 0.0 | 3 | db_error:4, timeout:4, http_404:3 |
| SUSPECT | `forward-benchmark-ledger` | schedule | Q4 | 18 | 0.0 | 3 | timeout:4, http_404:1, rate_limited:1 |
| SUSPECT | `pre-spike-scan` | schedule | Q4 | 18 | 0.0 | 5 | http_404:3, http_401_403:1, rate_limited:1 |
| SUSPECT | `scrape-events` | schedule | Q4 | 16 | 0.0 | 10 | http_401_403:21, http_404:10, timeout:4 |
| SUSPECT | `commodities-agent` | schedule | Q4 | 13 | 0.0 | 6 | http_404:3 |
| SUSPECT | `full-site-js-errors` | schedule | Q3 | 12 | 16.67 | 6 | http_404:16, timeout:1 |
| SUSPECT | `automated-reporting` | schedule | Q4 | 11 | 0.0 | 8 | timeout:6, http_404:2, rate_limited:2 |
| SUSPECT | `money-ready-snapshot` | schedule | Q3 | 11 | 20.0 | 5 | timeout:3, failed_step:1 |
| SUSPECT | `ai-leaderboard-freshness` | schedule | Q4 | 9 | 0.0 | 3 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `edge-stability-refresh` | schedule | Q4 | 9 | 0.0 | 3 | timeout:4, http_404:1, rate_limited:1 |
| SUSPECT | `operator-review-today` | schedule | Q4 | 9 | 0.0 | 3 | timeout:3, rate_limited:2, http_404:1 |
| SUSPECT | `rsi5070-forward-snapshot` | schedule | Q4 | 9 | 0.0 | 3 | timeout:4, http_404:3, rate_limited:1 |
| SUSPECT | `stocksunify2-pull` | schedule | Q4 | 9 | 0.0 | 3 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `academic-strategies-daily` | schedule | Q4 | 8 | 0.0 | 3 | http_404:2, db_error:1, http_401_403:1 |
| SUSPECT | `blacklist-reconciler` | schedule | Q4 | 8 | 0.0 | 3 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `db-backup-email` | schedule | Q4 | 8 | 0.0 | 3 | timeout:2, http_404:1 |
| SUSPECT | `eq-forward-tracker` | schedule | Q3 | 8 | 42.86 | 5 | failed_step:4 |
| SUSPECT | `incidents-enhancements-nightly` | schedule | Q4 | 8 | 0.0 | 3 | http_404:1 |
| SUSPECT | `incubator-pipeline` | schedule | Q4 | 8 | 0.0 | 3 | http_404:1 |
| SUSPECT | `ml-battleground-retrain` | schedule | Q4 | 8 | 0.0 | 3 | file_not_found:2, http_404:1 |
| … | +245 more in JSON | | | | | | |

## Long-running / heavy workflows (cost risk, green or not)

| Avg min/run | Total min | Wasted | Runs | Workflow | Event | Severity |
|---|---|---|---|---|---|---|
| 343.6 | 11338.0 | 0.0 | 33 | `discord-bot` | schedule | CONDITION |
| 185.2 | 741.0 | 0.0 | 4 | `branch-large-file-dup-guard` | schedule | SUSPECT |
| 122.2 | 733.0 | 0.0 | 6 | `2hour_challenge` | schedule | CLEAN_IN_WINDOW |
| 74.3 | 5649.0 | 1540.5 | 76 | `audit-dashboard` | schedule | FAIL |
| 53.0 | 5620.0 | 0.0 | 106 | `alpha-engine-live` | schedule | FAIL |
| 43.0 | 43.0 | 0.0 | 1 | `ml-monthly-retrain` | schedule | SUSPECT |
| 37.6 | 753.0 | 0.0 | 20 | `strategy-exploration` | schedule | FAIL |
| 33.0 | 3205.0 | 0.0 | 97 | `dynamic-alpha-engine` | schedule | SUSPECT |
| 30.0 | 959.0 | 0.0 | 32 | `mirror-site` | schedule | SUSPECT |

Regenerate: `python tools/sweep_schedule.py`.
