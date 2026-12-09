# Scheduled workflow review - 2026-12-09

All **348** scheduled workflows reviewed mechanically: log presence, run status, code presence, cache, skip, long-run and static defects. One record per workflow in `WORKFLOWS/<slug>/triage/SCHEDULED-REVIEW-2026-12-09.md`.

This is a **mechanical review**: it confirms what evidence exists and what to do next. It is not a verdict that a workflow works.

Notes on counts: `INDEX.json` has two scheduled numbers - `counts.scheduled` **341** (by *category*) and `event_types.schedule` **348** (by *event type*). They are different taxonomies, not a contradiction; this review uses **348**. 'Logs held' is the actual `*.log.gz` count on disk, not the older log manifest.

## Actions

| Action | Count |
|---|---|
| MONITOR | 73 |
| OK | 68 |
| CACHE | 66 |
| REVIEW | 63 |
| INSPECT | 44 |
| FIX | 23 |
| LEAVE | 7 |
| OPTIMIZE | 3 |
| RE-RUN | 1 |

## Sweep severity

| Severity | Count |
|---|---|
| CLEAN_IN_WINDOW | 161 |
| CONDITION | 101 |
| SUSPECT | 62 |
| FAIL | 18 |
| UNVERIFIED | 6 |

## Evidence coverage

- With workflow YAML: **348/348**
- With at least one log: **342/348**
- With a completed run: **340/348**
- Long-run (avg >= 30 min or job >= 30 min): **12**
- No pip cache: **175**

## FIX (23)

| Workflow | Runs | Fail% | Avg | Last conclusion | Signals |
|---|---|---|---|---|---|
| `meme-scanner-v2` | 1174 | 0.0 | 1.0 | success | traceback:3 |
| `copy-trader-intelligence` | 252 | 2.13 | 26.8 | success | timeout:19, traceback:5, failed_step:5 |
| `master-automation-scheduler` | 249 | 3.17 | 1.1 | success | module_not_found:25, failed_step:1 |
| `mysql-trading-sync` | 191 | 0.0 | 3.7 | success | module_not_found:17 |
| `alpha-engine-live` | 106 | 0.0 | 53.0 | success | timeout:162, http_401_403:39, file_not_found:36 |
| `backfill` | 106 | 15.62 | 3.9 | failure | timeout:5, db_error:3, traceback:2 |
| `audit-dashboard` | 76 | 27.27 | 74.3 | success | timeout:532, rate_limited:26, http_401_403:18 |
| `fx-cost-overlap` | 36 | 0.0 | 3.8 | success | module_not_found:2 |
| `audit3-ledger` | 32 | 0.0 | 4.0 | success | timeout:6, module_not_found:4, http_404:2 |
| `gha-skipped-run-gate` | 22 | 9.09 | 2.9 | failure | - |
| `strategy-exploration` | 20 | 0.0 | 37.6 | success | timeout:16, failed_step:5, rate_limited:4 |
| `forward-ledger-sync` | 14 | 0.0 | 2.0 | success | module_not_found:1 |
| `worldclass-pipeline` | 11 | 0.0 | 11.8 | success | http_401_403:42, traceback:14, db_error:14 |
| `ab_analysis` | 10 | 0.0 | 2.0 | success | traceback:4, db_error:4 |
| `hyro-bridge-regen` | 8 | 0.0 | 1.4 | success | module_not_found:1, file_not_found:1 |
| `ml-battleground-retrain` | 8 | 0.0 | 2.0 | failure | file_not_found:2 |
| `worldclass-intelligence` | 8 | 0.0 | 4.9 | success | http_401_403:12, traceback:2, module_not_found:2 |
| `etf-forward-tracker` | 7 | 33.33 | 1.1 | failure | failed_step:2 |
| `ai-model-portfolios-daily` | 6 | 0.0 | 5.0 | success | http_404:8, http_401_403:6, traceback:2 |
| `hc-parity` | 6 | 60.0 | 1.0 | failure | failed_step:2 |
| `branch-large-file-dup-guard` | 4 | 0.0 | 185.2 | failure | timeout:5, rate_limited:1 |
| `monthly-calibrator-refit` | 1 | 0.0 | 1.0 | success | traceback:1, file_not_found:1 |
| `poc-picks-checkpoint` | None | None | None | success | traceback:1, module_not_found:1 |

## REVIEW (63)

| Workflow | Runs | Fail% | Avg | Last conclusion | Signals |
|---|---|---|---|---|---|
| `tv-paper-tpsl-watchdog` | 700 | 0.0 | 1.0 | success | - |
| `torontoevent-deploy-riseoftheclaw` | 641 | 0.0 | 4.4 | success | timeout:69, http_404:50, failed_step:5 |
| `deploy-findcryptopairs-ftp` | 403 | 0.0 | 1.1 | success | timeout:182 |
| `multi-asset-scanner` | 395 | 0.0 | 2.6 | success | http_404:50, failed_step:25 |
| `claudes-test-portfolios` | 386 | 0.0 | 2.3 | success | timeout:50, failed_step:1 |
| `quan-engine-live` | 384 | 8.0 | 3.1 | success | failed_step:5 |
| `cross-aggregator` | 379 | 0.0 | 3.5 | success | file_not_found:494 |
| `db-freshness-guardian` | 250 | 11.32 | 1.3 | success | failed_step:9 |
| `analyst-tracker` | 241 | 0.0 | 2.2 | success | http_401_403:513 |
| `deploy-battleground-ftp` | 228 | 0.0 | 1.2 | success | timeout:144 |
| `baby-strat-forward-paper` | 199 | 0.0 | 20.1 | success | rate_limited:36, http_401_403:19, timeout:1 |
| `coinglass-scanner` | 197 | 2.08 | 3.4 | success | http_401_403:33, http_404:14, rate_limited:3 |
| `torontoevent-rapid-validation` | 194 | 0.0 | 1.0 | success | timeout:51 |
| `dashboard-pick-trader` | 192 | 0.0 | 1.2 | success | file_not_found:17 |
| `live-monitor-refresh` | 192 | 0.0 | 1.3 | success | - |
| `mega-mutation-tracker` | 192 | 0.0 | 1.6 | success | rate_limited:15 |
| `picks-now-live-pnl` | 191 | 0.0 | 4.1 | success | - |
| `meme-scanner` | 160 | 0.0 | 1.1 | success | timeout:14 |
| `strategy-hub-db-publish` | 119 | 0.0 | 2.0 | success | http_404:10 |
| `gha-failure-digest` | 99 | 0.0 | 1.3 | success | failed_step:36, rate_limited:6, http_404:2 |
| `forward-signal-scanner` | 98 | 0.0 | 6.3 | success | timeout:2 |
| `crypto-smart-picks` | 97 | 0.0 | 1.4 | success | - |
| `live_spike_trading` | 97 | 0.0 | 15.0 | success | timeout:9, http_401_403:1, rate_limited:1 |
| `social-prediction-tracker` | 97 | 0.0 | 7.2 | success | http_401_403:910, timeout:7, rate_limited:7 |
| `genome-daily-pipeline` | 75 | 13.04 | 26.0 | success | http_401_403:36, rate_limited:12, failed_step:9 |
| `claude-gainer-tracker` | 59 | 0.0 | 2.6 | success | timeout:12 |
| `master-picks-health` | 51 | 0.0 | 1.0 | success | - |
| `rapid-validation-claudecode_feb152026` | 50 | 0.0 | 1.1 | success | - |
| `ueps-pick-runner` | 49 | 0.0 | 13.0 | success | timeout:12, rate_limited:5, http_401_403:1 |
| `forward-observations-ingest` | 48 | 0.0 | 1.1 | success | http_404:2 |
| `crypto-winner-scan` | 33 | 0.0 | 1.0 | success | - |
| `data-pipeline-test` | 32 | 0.0 | 5.1 | success | http_401_403:20 |
| `ml-model-autotraining` | 32 | 0.0 | 4.9 | success | timeout:6, rate_limited:2 |
| `refresh-top-movies` | 32 | 0.0 | 1.1 | success | - |
| `anti-overfit-gate` | 31 | 0.0 | 1.9 | success | - |
| `fetch-movies-v3` | 27 | 0.0 | 1.1 | success | - |
| `picks-now-refresh` | 24 | 0.0 | 15.2 | success | http_404:422, timeout:6, failed_step:2 |
| `audit3-health` | 16 | 0.0 | 1.0 | success | - |
| `commodities-agent` | 13 | 0.0 | 2.3 | success | http_404:3 |
| `optimize-score-thresholds` | 11 | 0.0 | 2.4 | success | - |
| `pick-data-quality-gate` | 11 | 0.0 | 1.0 | success | - |
| `cross-db-audit` | 10 | 0.0 | 1.0 | success | - |
| `ai-leaderboard-freshness` | 9 | 0.0 | 3.1 | success | timeout:3, rate_limited:1 |
| `rsi5070-forward-snapshot` | 9 | 0.0 | 3.4 | success | timeout:4, rate_limited:1 |
| `blacklist-reconciler` | 8 | 0.0 | 2.1 | success | timeout:3, rate_limited:1 |
| `daily-scrutiny-engine` | 8 | 0.0 | 3.1 | success | - |
| `hyro-daily` | 8 | 0.0 | 4.1 | success | - |
| `pick-funnel-nightly` | 8 | 0.0 | 2.0 | success | timeout:1 |
| `smart-money-tracker` | 8 | 0.0 | 3.5 | success | http_404:20, timeout:8 |
| `swarm-pick-review` | 8 | 0.0 | 2.6 | success | timeout:3, rate_limited:1 |
| `daily-picks-snapshot` | 7 | 0.0 | 1.0 | success | - |
| `sec-edgar-fetch` | 7 | 0.0 | 1.0 | success | - |
| `daily-miracle-scan` | 6 | 0.0 | 1.0 | success | - |
| `growth-stock-screener-daily` | 6 | 0.0 | 3.3 | success | timeout:3, rate_limited:1 |
| `swing_screener_daily` | 6 | 0.0 | 3.0 | success | timeout:3, rate_limited:1 |
| `full-suite-timing` | 4 | 0.0 | 6.0 | success | timeout:10 |
| `deals-refresh` | 2 | 0.0 | 1.0 | success | - |
| `beta-portfolio-refresh` | 1 | 0.0 | 1.0 | success | timeout:1 |
| `bt-backtest-trades-sync` | 1 | 0.0 | 7.0 | success | timeout:7, db_error:2 |
| `value_screener_weekly` | 1 | 0.0 | 13.0 | success | timeout:3, rate_limited:1 |
| `weekly-filter` | 1 | 0.0 | 1.0 | success | - |
| `ai-tournament-pipeline` | None | None | None | skipped | - |
| `value_resolver_quarterly` | None | None | None | success | timeout:3 |

## INSPECT (44)

| Workflow | Runs | Fail% | Avg | Last conclusion | Signals |
|---|---|---|---|---|---|
| `deploy-riseoftheclaw` | 393 | 1.08 | 4.3 | success | http_404:58, timeout:31, rate_limited:29 |
| `regime-terminal` | 389 | 9.38 | 3.2 | success | timeout:7, failed_step:7, http_401_403:2 |
| `actions-failure-guardian` | 378 | 0.0 | 3.1 | success | timeout:32, rate_limited:8, failed_step:1 |
| `crypto-intraday-sim` | 377 | 3.26 | 2.5 | success | timeout:33, file_not_found:27, failed_step:4 |
| `qa-market-validation` | 222 | 11.11 | 9.8 | success | timeout:28, failed_step:4 |
| `audit-drift-telemetry` | 215 | 0.0 | 1.0 | success | timeout:19, failed_step:1 |
| `torontoevent-backtest-and-deploy` | 207 | 0.0 | 3.9 | success | http_404:68, timeout:4 |
| `alpha-engine-fast` | 206 | 0.0 | 29.6 | cancelled | timeout:176, http_401_403:76, file_not_found:18 |
| `signal-recorder` | 202 | 0.0 | 3.7 | success | failed_step:2 |
| `outcome-resolver` | 197 | 0.0 | 6.1 | success | http_404:32, db_error:18, timeout:16 |
| `portfolio-trackers` | 195 | 4.17 | 3.5 | success | timeout:6, failed_step:4 |
| `forward-tracking-v2` | 194 | 0.0 | 2.5 | success | http_404:48 |
| `obi-snapshot` | 194 | 0.0 | 1.4 | success | timeout:4, failed_step:1 |
| `momentum-tracker` | 193 | 0.0 | 1.2 | success | failed_step:1 |
| `smart-picks-tracker` | 192 | 0.0 | 1.5 | success | timeout:4, failed_step:1 |
| `test-portfolios` | 190 | 0.0 | 1.1 | success | timeout:8, failed_step:2 |
| `dynamic-alpha-engine` | 97 | 0.0 | 33.0 | success | timeout:190, http_401_403:57, db_error:31 |
| `top-gainers-scan` | 84 | 0.0 | 1.1 | success | http_404:8, db_error:3 |
| `mutation-lab` | 66 | 0.0 | 13.6 | success | timeout:3, failed_step:1 |
| `backtest-and-deploy` | 54 | 0.0 | 4.4 | success | http_404:14, http_401_403:2, rate_limited:2 |
| `gha-quality-framework` | 52 | 68.75 | 1.1 | success | timeout:61, failed_step:6 |
| `forward_test` | 49 | 0.0 | 1.9 | success | db_error:2 |
| `gha-summary-report` | 39 | 36.36 | 7.7 | success | timeout:11, failed_step:2 |
| `feature-signals-hourly` | 24 | 0.0 | 2.3 | success | http_404:2 |
| `forex-agent` | 24 | 0.0 | 2.2 | success | http_404:2, http_401_403:1, rate_limited:1 |
| `backtest-trades-import` | 22 | 0.0 | 1.8 | success | timeout:2, db_error:1 |
| `db-sync-to-mirror` | 19 | 0.0 | 2.6 | success | db_error:4, timeout:4, http_401_403:1 |
| `pre-spike-scan` | 18 | 0.0 | 1.7 | success | http_404:3, http_401_403:1, rate_limited:1 |
| `scrape-events` | 16 | 0.0 | 3.5 | success | http_401_403:21, http_404:9, timeout:4 |
| `full-site-js-errors` | 12 | 16.67 | 6.2 | success | http_404:4, timeout:1 |
| `money-ready-snapshot` | 11 | 20.0 | 5.0 | success | timeout:3, failed_step:1 |
| `academic-strategies-daily` | 8 | 0.0 | 6.0 | success | http_404:2, db_error:1, http_401_403:1 |
| `eq-forward-tracker` | 8 | 42.86 | 4.6 | success | failed_step:4 |
| `mysql-stale-picks-resolver` | 8 | 0.0 | 2.4 | success | http_404:1 |
| `alpha-engine-daily-picks` | 7 | 0.0 | 3.1 | success | http_404:32, timeout:4 |
| `pead-shadow-collector` | 6 | 0.0 | 7.3 | success | http_404:16 |
| `penny-skyrocket-runner` | 6 | 0.0 | 1.8 | success | http_404:2 |
| `penny-stock-picks` | 6 | 0.0 | 7.2 | success | timeout:2, http_404:2 |
| `stocksunify2-ledger-port` | 6 | 0.0 | 3.7 | success | failed_step:1, http_401_403:1, rate_limited:1 |
| `gha-job-census` | 2 | 50.0 | 1.0 | success | http_404:4, failed_step:1 |
| `news-video-healthcheck` | 2 | 0.0 | 1.0 | success | http_404:18 |
| `h004-backtest` | 1 | 0.0 | 3.0 | success | http_404:1 |
| `ml-monthly-retrain` | 1 | 0.0 | 43.0 | success | http_401_403:138, http_404:2 |
| `simulation-picks-resolver` | 1 | 0.0 | 1.0 | success | http_404:2 |

## RE-RUN (1)

| Workflow | Runs | Fail% | Avg | Last conclusion | Signals |
|---|---|---|---|---|---|
| `battle_test` | None | None | None | success | - |

