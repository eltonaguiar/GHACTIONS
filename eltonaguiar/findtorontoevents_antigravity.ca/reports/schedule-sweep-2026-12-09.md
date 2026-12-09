# Schedule sweep — mechanical log scan (2026-12-09)

Scope: 348 schedule-event workflows, 348 recurring (crons>0), 154 high-run (>=50), 9 long-run (avg >=30 min/run), 32 heavy (>=1000 min total). Swept union: 365.

Method: scan retained gzip logs for failure signatures. **Counts only** — no raw log lines are published. No GitHub API calls. A clean scan is *not* a review; it means no signature matched inside the logs we hold.

## Severity

| Severity | Count | Meaning |
|---|---|---|
| FAIL | 14 | Traceback / import error in log |
| SUSPECT | 112 | failed step, 404 or DB error |
| CONDITION | 66 | rate-limit / auth / timeout / permission |
| CLEAN_IN_WINDOW | 165 | no signature matched in held logs |
| UNVERIFIED | 8 | no log retained |

## Signature totals

| Signature | Hits |
|---|---|
| http_404 | 1471 |
| http_401_403 | 1094 |
| timeout | 705 |
| rate_limited | 120 |
| file_not_found | 93 |
| failed_step | 46 |
| db_error | 32 |
| traceback | 23 |
| module_not_found | 18 |
| permission | 7 |

## Priority worklist (FAIL/SUSPECT first, then by runs)

| Severity | Workflow | Event | Q | Runs | Fail% | Logs | Top signatures |
|---|---|---|---|---|---|---|---|
| FAIL | `master-automation-scheduler` | schedule | Q2 | 249 | 3.17 | 2 | http_404:4, module_not_found:2 |
| FAIL | `mysql-trading-sync` | schedule | Q2 | 191 | 0.0 | 2 | http_404:141, module_not_found:3 |
| FAIL | `alpha-engine-live` | schedule | Q2 | 106 | 0.0 | 2 | timeout:41, http_404:17, file_not_found:8 |
| FAIL | `audit-dashboard` | schedule | Q3 | 76 | 27.27 | 1 | timeout:31, http_404:17, http_401_403:4 |
| FAIL | `fx-cost-overlap` | schedule | Q4 | 36 | 0.0 | 2 | http_401_403:1, module_not_found:1 |
| FAIL | `audit3-ledger` | schedule | Q4 | 32 | 0.0 | 2 | timeout:6, http_404:4, module_not_found:4 |
| FAIL | `strategy-exploration` | schedule | Q4 | 20 | 0.0 | 1 | timeout:4, http_404:2, rate_limited:1 |
| FAIL | `forward-ledger-sync` | schedule | Q4 | 14 | 0.0 | 2 | module_not_found:1 |
| FAIL | `worldclass-pipeline` | schedule | Q4 | 11 | 0.0 | 14 | http_401_403:18, traceback:6, db_error:6 |
| FAIL | `ab_analysis` | schedule | Q4 | 10 | 0.0 | 2 | traceback:3, db_error:3 |
| FAIL | `hyro-bridge-regen` | schedule | Q4 | 8 | 0.0 | 2 | module_not_found:1, file_not_found:1 |
| FAIL | `worldclass-intelligence` | schedule | Q4 | 8 | 0.0 | 2 | http_401_403:6, traceback:1, module_not_found:1 |
| FAIL | `monthly-calibrator-refit` | schedule | Q4 | 1 | 0.0 | 2 | traceback:1, file_not_found:1 |
| FAIL | `poc-picks-checkpoint` | schedule | Q? | 0 | None | 2 | traceback:1, module_not_found:1 |
| SUSPECT | `ci-tests` | pull_request | Q1 | 849 | 60.73 | 2 | timeout:54, http_401_403:18, rate_limited:14 |
| SUSPECT | `secret-scan` | schedule | Q2 | 677 | 0.38 | 1 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `torontoevent-deploy-riseoftheclaw` | schedule | Q2 | 641 | 0.0 | 2 | http_401_403:24, http_404:18, timeout:9 |
| SUSPECT | `multi-asset-scanner` | schedule | Q2 | 395 | 0.0 | 2 | http_404:6, failed_step:3, http_401_403:2 |
| SUSPECT | `deploy-riseoftheclaw` | schedule | Q2 | 393 | 1.08 | 3 | http_401_403:45, http_404:40, rate_limited:5 |
| SUSPECT | `signal-engine` | schedule | Q2 | 388 | 0.0 | 2 | http_404:1 |
| SUSPECT | `claudes-test-portfolios` | schedule | Q2 | 386 | 0.0 | 2 | timeout:6, http_404:3 |
| SUSPECT | `quan-engine-live` | schedule | Q2 | 384 | 8.0 | 4 | failed_step:2 |
| SUSPECT | `polymarket-signals` | schedule | Q2 | 380 | 0.0 | 2 | http_404:3 |
| SUSPECT | `actions-failure-guardian` | schedule | Q2 | 378 | 0.0 | 2 | http_404:10, rate_limited:4, timeout:3 |
| SUSPECT | `claude-gainer-ml-live` | schedule | Q2 | 378 | 0.0 | 2 | http_404:3 |
| SUSPECT | `now-scanner` | schedule | Q2 | 378 | 0.0 | 2 | timeout:11, rate_limited:4, http_404:3 |
| SUSPECT | `copy-trader-intelligence` | schedule | Q2 | 252 | 2.13 | 1 | http_404:2, http_401_403:1, timeout:1 |
| SUSPECT | `db-freshness-guardian` | schedule | Q1 | 250 | 11.32 | 3 | failed_step:9 |
| SUSPECT | `audit-drift-telemetry` | schedule | Q2 | 215 | 0.0 | 2 | http_404:6, timeout:3 |
| SUSPECT | `torontoevent-backtest-and-deploy` | schedule | Q2 | 207 | 0.0 | 4 | http_404:6 |
| SUSPECT | `baby-strat-forward-paper` | schedule | Q2 | 199 | 0.0 | 2 | rate_limited:6, http_401_403:4, http_404:3 |
| SUSPECT | `coinglass-scanner` | schedule | Q2 | 197 | 2.08 | 2 | http_401_403:7, http_404:1, rate_limited:1 |
| SUSPECT | `outcome-resolver` | schedule | Q2 | 197 | 0.0 | 2 | http_404:4, timeout:2, db_error:2 |
| SUSPECT | `forward-tracking-v2` | schedule | Q2 | 194 | 0.0 | 2 | http_404:8, http_401_403:1 |
| SUSPECT | `obi-snapshot` | schedule | Q2 | 194 | 0.0 | 2 | timeout:4, failed_step:1 |
| SUSPECT | `darwin-evolution` | schedule | Q2 | 192 | 0.0 | 2 | http_401_403:15, timeout:9, http_404:4 |
| SUSPECT | `signal-integrator` | schedule | Q2 | 192 | 0.0 | 2 | timeout:6, http_404:2, rate_limited:2 |
| SUSPECT | `skyrocket-detector` | schedule | Q2 | 192 | 0.0 | 2 | timeout:11, http_404:6, rate_limited:4 |
| SUSPECT | `smart-picks-tracker` | schedule | Q2 | 192 | 0.0 | 2 | timeout:4, failed_step:1 |
| SUSPECT | `strategy-funnel-hourly` | schedule | Q2 | 192 | 0.0 | 2 | timeout:6, rate_limited:3, http_404:2 |
| SUSPECT | `mercury2-scan` | schedule | Q2 | 191 | 0.0 | 2 | http_404:3, http_401_403:1 |
| SUSPECT | `test-portfolios` | schedule | Q2 | 190 | 0.0 | 1 | http_404:1 |
| SUSPECT | `kimi-feb172026-live` | schedule | Q2 | 151 | 0.0 | 4 | http_404:2, rate_limited:1 |
| SUSPECT | `kimi-goldmine-collector` | schedule | Q2 | 120 | 0.0 | 2 | timeout:35, http_404:6, rate_limited:3 |
| SUSPECT | `backfill` | schedule | Q1 | 106 | 15.62 | 2 | http_404:2, timeout:2 |
| SUSPECT | `signal_tracking` | schedule | Q2 | 104 | 0.0 | 2 | timeout:9, http_404:3, rate_limited:3 |
| SUSPECT | `market_beating` | schedule | Q2 | 100 | 0.0 | 2 | timeout:9, rate_limited:5, http_404:3 |
| SUSPECT | `gha-failure-digest` | schedule | Q4 | 99 | 0.0 | 2 | failed_step:11, rate_limited:2, http_404:1 |
| SUSPECT | `forward-signal-scanner` | schedule | Q4 | 98 | 0.0 | 2 | http_404:30, timeout:2 |
| SUSPECT | `dynamic-alpha-engine` | schedule | Q4 | 97 | 0.0 | 2 | timeout:31, http_401_403:8, http_404:6 |
| SUSPECT | `fc-crypto-pro` | schedule | Q4 | 97 | 0.0 | 2 | http_404:2, http_401_403:2 |
| SUSPECT | `prediction-market-agents` | schedule | Q4 | 97 | 0.0 | 2 | http_404:3 |
| SUSPECT | `social-prediction-tracker` | schedule | Q4 | 97 | 0.0 | 2 | http_401_403:388, http_404:4, rate_limited:2 |
| SUSPECT | `system-health-check` | schedule | Q4 | 97 | 0.0 | 2 | http_404:2 |
| SUSPECT | `top-gainers-scan` | schedule | Q4 | 84 | 0.0 | 2 | http_404:1, db_error:1 |
| SUSPECT | `walkforward-gate` | pull_request | Q4 | 76 | 0.0 | 1 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `genome-daily-pipeline` | schedule | Q3 | 75 | 13.04 | 3 | failed_step:3 |
| SUSPECT | `claude-gainer-tracker` | schedule | Q4 | 59 | 0.0 | 5 | http_404:3, timeout:3 |
| SUSPECT | `self_optimizing_trading` | schedule | Q3 | 58 | 28.57 | 2 | timeout:9, rate_limited:5, http_404:3 |
| SUSPECT | `dna_strategy_pipeline` | schedule | Q4 | 56 | 0.0 | 14 | http_401_403:277, http_404:162 |
| SUSPECT | `backtest-and-deploy` | schedule | Q4 | 54 | 0.0 | 2 | http_404:11, http_401_403:2, rate_limited:2 |
| SUSPECT | `autonomous_trading` | schedule | Q4 | 53 | 0.0 | 2 | timeout:9, http_404:3, rate_limited:3 |
| SUSPECT | `gha-quality-framework` | schedule | Q3 | 52 | 68.75 | 4 | timeout:34, failed_step:3 |
| SUSPECT | `deploy-vetted-picks` | schedule | Q4 | 49 | 0.0 | 2 | timeout:6, http_404:2, rate_limited:2 |
| SUSPECT | `forward_test` | schedule | Q4 | 49 | 0.0 | 2 | db_error:1 |
| SUSPECT | `live_trading` | schedule | Q4 | 49 | 0.0 | 2 | http_404:2 |
| SUSPECT | `ueps-pick-runner` | schedule | Q4 | 49 | 0.0 | 2 | timeout:6, http_404:4, rate_limited:2 |
| SUSPECT | `forward-observations-ingest` | schedule | Q4 | 48 | 0.0 | 2 | http_404:2 |
| SUSPECT | `gha-summary-report` | schedule | Q3 | 39 | 36.36 | 2 | timeout:9, failed_step:2 |
| SUSPECT | `mirror-site` | schedule | Q4 | 32 | 0.0 | 2 | http_404:292, timeout:10, rate_limited:4 |
| SUSPECT | `ml-model-autotraining` | schedule | Q4 | 32 | 0.0 | 2 | timeout:6, http_404:2, rate_limited:2 |
| SUSPECT | `feature-signals-hourly` | schedule | Q4 | 24 | 0.0 | 2 | http_404:3 |
| SUSPECT | `forex-agent` | schedule | Q4 | 24 | 0.0 | 2 | http_404:2, http_401_403:1, rate_limited:1 |
| SUSPECT | `picks-now-refresh` | schedule | Q4 | 24 | 0.0 | 2 | http_404:422, timeout:6, failed_step:2 |
| SUSPECT | `backtest-trades-import` | schedule | Q4 | 22 | 0.0 | 2 | timeout:2, db_error:1 |
| SUSPECT | `db-sync-to-mirror` | schedule | Q4 | 19 | 0.0 | 2 | db_error:4, timeout:4, http_404:3 |
| SUSPECT | `forward-benchmark-ledger` | schedule | Q4 | 18 | 0.0 | 2 | timeout:4, http_404:1, rate_limited:1 |
| SUSPECT | `pre-spike-scan` | schedule | Q4 | 18 | 0.0 | 2 | http_404:2, http_401_403:1, rate_limited:1 |
| SUSPECT | `scrape-events` | schedule | Q4 | 16 | 0.0 | 3 | http_401_403:21, http_404:10, db_error:4 |
| SUSPECT | `commodities-agent` | schedule | Q4 | 13 | 0.0 | 2 | http_404:2 |
| SUSPECT | `full-site-js-errors` | schedule | Q3 | 12 | 16.67 | 2 | http_404:8, timeout:1 |
| SUSPECT | `automated-reporting` | schedule | Q4 | 11 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `ai-leaderboard-freshness` | schedule | Q4 | 9 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `edge-stability-refresh` | schedule | Q4 | 9 | 0.0 | 2 | timeout:4, http_404:1, rate_limited:1 |
| SUSPECT | `operator-review-today` | schedule | Q4 | 9 | 0.0 | 2 | timeout:3, rate_limited:2, http_404:1 |
| SUSPECT | `rsi5070-forward-snapshot` | schedule | Q4 | 9 | 0.0 | 2 | timeout:4, http_404:3, rate_limited:1 |
| SUSPECT | `stocksunify2-pull` | schedule | Q4 | 9 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `academic-strategies-daily` | schedule | Q4 | 8 | 0.0 | 2 | http_404:2, db_error:1, http_401_403:1 |
| SUSPECT | `blacklist-reconciler` | schedule | Q4 | 8 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `db-backup-email` | schedule | Q4 | 8 | 0.0 | 2 | timeout:2, http_404:1 |
| SUSPECT | `eq-forward-tracker` | schedule | Q3 | 8 | 42.86 | 3 | failed_step:4 |
| SUSPECT | `incidents-enhancements-nightly` | schedule | Q4 | 8 | 0.0 | 2 | http_404:1 |
| SUSPECT | `incubator-pipeline` | schedule | Q4 | 8 | 0.0 | 2 | http_404:1 |
| SUSPECT | `ml-battleground-retrain` | schedule | Q4 | 8 | 0.0 | 2 | file_not_found:2, http_404:1 |
| SUSPECT | `ml-gatekeeper-train-ab` | schedule | Q4 | 8 | 0.0 | 4 | timeout:6, http_404:2, rate_limited:2 |
| SUSPECT | `mysql-stale-picks-resolver` | schedule | Q4 | 8 | 0.0 | 2 | http_404:1 |
| SUSPECT | `populate-alpha-macro-daily` | schedule | Q4 | 8 | 0.0 | 2 | http_404:1 |
| SUSPECT | `prune-strategy-performance` | schedule | Q4 | 8 | 0.0 | 2 | http_404:1 |
| SUSPECT | `smart-money-tracker` | schedule | Q4 | 8 | 0.0 | 5 | http_404:20, http_401_403:5, timeout:2 |
| SUSPECT | `statistical_validation` | schedule | Q4 | 8 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `swarm-pick-review` | schedule | Q4 | 8 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `alpha-engine-daily-picks` | schedule | Q4 | 7 | 0.0 | 1 | http_404:8, timeout:1 |
| SUSPECT | `etf-forward-tracker` | schedule | Q3 | 7 | 33.33 | 3 | failed_step:2 |
| SUSPECT | `ai-model-portfolios-daily` | schedule | Q4 | 6 | 0.0 | 2 | http_404:8, http_401_403:6 |
| SUSPECT | `growth-stock-screener-daily` | schedule | Q4 | 6 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `pead-shadow-collector` | schedule | Q4 | 6 | 0.0 | 2 | http_404:14, http_401_403:7 |
| SUSPECT | `penny-skyrocket-runner` | schedule | Q4 | 6 | 0.0 | 2 | http_404:2 |
| SUSPECT | `penny-stock-picks` | schedule | Q4 | 6 | 0.0 | 4 | timeout:2, http_404:2 |
| SUSPECT | `stocks-daily-stocksunify` | schedule | Q4 | 6 | 0.0 | 2 | http_404:2, http_401_403:1, rate_limited:1 |
| SUSPECT | `swing_screener_daily` | schedule | Q4 | 6 | 0.0 | 2 | http_404:3, timeout:3, rate_limited:1 |
| SUSPECT | `branch-large-file-dup-guard` | schedule | Q4 | 4 | 0.0 | 2 | timeout:5, http_404:3, rate_limited:1 |
| SUSPECT | `gha-job-census` | schedule | Q3 | 2 | 50.0 | 2 | http_404:4, failed_step:1 |
| SUSPECT | `news-video-healthcheck` | schedule | Q4 | 2 | 0.0 | 2 | http_404:18 |
| SUSPECT | `bt-backtest-trades-sync` | schedule | Q4 | 1 | 0.0 | 2 | timeout:7, db_error:2 |
| SUSPECT | `h004-backtest` | schedule | Q4 | 1 | 0.0 | 2 | http_404:1 |
| SUSPECT | `ml-monthly-retrain` | schedule | Q4 | 1 | 0.0 | 2 | http_401_403:138, http_404:2 |
| SUSPECT | `mutation-analysis-report` | schedule | Q4 | 1 | 0.0 | 2 | http_404:1 |
| SUSPECT | `peer-claim-verification` | schedule | Q4 | 1 | 0.0 | 2 | timeout:3, http_404:1, rate_limited:1 |
| SUSPECT | `secret-rotation-reminder` | schedule | Q4 | 1 | 0.0 | 2 | http_404:1 |
| SUSPECT | `simulation-picks-resolver` | schedule | Q4 | 1 | 0.0 | 2 | http_404:2 |
| … | +245 more in JSON | | | | | | |

## Long-running / heavy workflows (cost risk, green or not)

| Avg min/run | Total min | Wasted | Runs | Workflow | Event | Severity |
|---|---|---|---|---|---|---|
| 343.6 | 11338.0 | 0.0 | 33 | `discord-bot` | schedule | UNVERIFIED |
| 185.2 | 741.0 | 0.0 | 4 | `branch-large-file-dup-guard` | schedule | SUSPECT |
| 122.2 | 733.0 | 0.0 | 6 | `2hour_challenge` | schedule | CLEAN_IN_WINDOW |
| 74.3 | 5649.0 | 1540.5 | 76 | `audit-dashboard` | schedule | FAIL |
| 53.0 | 5620.0 | 0.0 | 106 | `alpha-engine-live` | schedule | FAIL |
| 43.0 | 43.0 | 0.0 | 1 | `ml-monthly-retrain` | schedule | SUSPECT |
| 37.6 | 753.0 | 0.0 | 20 | `strategy-exploration` | schedule | FAIL |
| 33.0 | 3205.0 | 0.0 | 97 | `dynamic-alpha-engine` | schedule | SUSPECT |
| 30.0 | 959.0 | 0.0 | 32 | `mirror-site` | schedule | SUSPECT |

Regenerate: `python tools/sweep_schedule.py`.
