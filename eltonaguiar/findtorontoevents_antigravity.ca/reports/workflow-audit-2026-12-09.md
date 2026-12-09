# Workflow inventory audit — 2026-12-09

Answers: what is active, what is non-scheduled, what is a one-off, what is financial,
what feeds the audit pages, and what is expensive/frequent.

## Counts

| Metric | Value |
|---|---|
| total | 442 |
| live active | 400 |
| live disabled | 19 |
| not in actions | 23 |
| non scheduled active | 67 |
| single run active | 69 |
| financial | 141 |
| audit feed producers | 31 |

## Event types (corpus)

| Event | Count |
|---|---|
| schedule | 348 |
| workflow_dispatch | 52 |
| pull_request | 23 |
| push | 10 |
| workflow_run | 4 |
| workflow_call | 3 |
| unknown | 2 |

## Active non-scheduled workflows (67)

| Workflow | Event | Runs | Last run | Branch | Conclusion | One-off? |
|---|---|---|---|---|---|---|
| `no-stale-db-passwords` | pull_request | 1072 | 2026-12-08 | tracker-classify-provenance | success | no |
| `deploy-competition-to-site` | workflow_run | 1013 | 2026-12-08 | main | success | no |
| `ci` | push | 895 | 2026-12-08 | main | success | no |
| `ci-tests` | pull_request | 849 | 2026-12-09 | main | failure | no |
| `workflow-lint` | pull_request | 808 | 2026-12-08 | tracker-classify-provenance | success | no |
| `protected-path-guard` | pull_request | 779 | 2026-12-08 | tracker-classify-provenance | failure | no |
| `conflict-marker-check` | pull_request | 733 | 2026-12-08 | tracker-classify-provenance | success | no |
| `tribunal-runtime-gate` | pull_request | 706 | 2026-12-08 | tracker-classify-provenance | success | no |
| `db-password-leak-guard` | pull_request | 590 | 2026-12-08 | tracker-classify-provenance | success | no |
| `panel-filename-guard` | pull_request | 512 | 2026-12-08 | tracker-classify-provenance | success | no |
| `verification-tests` | pull_request | 371 | 2026-12-08 | main | success | no |
| `masking-policy-lint` | pull_request | 341 | 2026-12-08 | fix/gha-scheduled-failures-20261208 | success | no |
| `schedule-guard-gate` | pull_request | 248 | 2026-12-08 | tracker-classify-provenance | success | no |
| `torontoevent-deploy-competition` | workflow_run | 191 | 2026-12-08 | main | success | no |
| `f821-gate` | pull_request | 173 | 2026-12-08 | tracker-classify-provenance | success | no |
| `validation-gates` | pull_request | 81 | 2026-12-08 | fix/fred-backend-circuit | success | no |
| `walkforward-gate` | pull_request | 76 | 2026-12-08 | fix/fred-backend-circuit | success | no |
| `hypothesis-registry-guard` | pull_request | 44 | 2026-12-08 | fix/concurrency-single-block-writers | success | no |
| `deploy-movieshows-all` | workflow_dispatch | 33 | 2026-12-08 | main | success | no |
| `money-ready-registry-gate` | pull_request | 24 | 2026-12-08 | main | success | no |
| `quant-auditor-fast-pr` | pull_request | 22 | 2026-12-08 | fix/gha-red-workflows-v2 | success | no |
| `deploy-fte-index` | workflow_run | 18 | 2026-12-08 | main | success | no |
| `deploy-fte-events-json` | workflow_run | 16 | 2026-12-08 | main | success | no |
| `php52-compat-lint` | pull_request | 15 | 2026-12-08 | dependabot/github_actions/actions/setup-python-7 | success | no |
| `bestiejob-page-qa` | pull_request | 12 | 2026-12-08 | main | success | no |
| `php52-gate` | pull_request | 12 | 2026-12-08 | dependabot/github_actions/actions/setup-python-7 | success | no |
| `ueps_smoke_tests` | pull_request | 11 | 2026-12-08 | fix/gha-red-workflows-v2 | success | no |
| `wsl-runner-manager` | workflow_dispatch | 6 | 2026-12-08 | fix/cancelled-ops-workflows | success | no |
| `deploy-movies-status-oracle` | workflow_dispatch | 4 | 2026-12-02 | main | success | no |
| `fix-battleground` | push | 4 | 2026-12-08 | main | success | no |
| `runner-smoke-test` | workflow_dispatch | 4 | 2026-11-26 | main | success | no |
| `dispatch-registry-changed` | push | 3 | 2026-12-08 | main | success | no |
| `deploy-fte-integrations` | push | 2 | 2026-12-08 | main | success | no |
| `guard-ops-workflows` | push | 2 | 2026-12-02 | main | success | no |
| `deploy-alpha-dashboard` | push | 1 | 2026-12-08 | main | success | yes |
| `deploy-fc-frontend` | push | 1 | 2026-12-08 | main | success | yes |
| `deploy-friendtracker` | push | 1 | 2026-12-08 | main | success | yes |
| `queue-reaper-selftest` | workflow_dispatch | 1 | 2026-12-08 | main | cancelled | yes |
| `torontoevent-deploy-live-monitor` | push | 1 | 2026-12-08 | main | success | yes |
| `won-pnl-contradiction-backfill` | workflow_dispatch | 1 | 2026-12-07 | main | success | yes |
| `_dynamic-runner-template` | workflow_call | None |  | - | never in sample | yes |
| `_schedule-fields` | workflow_call | None |  | - | never in sample | yes |
| `battleground-mass-backtest` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `db-credentials-test` | workflow_dispatch | None | 2026-11-26 | verify/self-hosted-routing | success | yes |
| `deploy-bestiejob-page` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `deploy-fc-api-env-godaddy` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `deploy-fc-api-hotfix` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `deploy-movieshows2` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `deploy-movieshows3-hotfix` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `fetch-movies` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `fix-ghost-cards` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `gha-scan-job` | workflow_call | None |  | - | never in sample | yes |
| `mysql_dedup_fix` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `ops-ftp-docroot-probe` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `ops-ftp-docroot-test` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `ops-ftp-locate` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `ops-ftp-matrix` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `ops-ftp-names` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `ops-ftp-php-test` | workflow_dispatch | None | 2026-11-26 | main | success | yes |
| `ops-htaccess-audit` | workflow_dispatch | None | 2026-11-26 | main | success | yes |

## Single-run active workflows (69)

Likely one-off fixes or manual probes. Zero cost while disabled; review only if re-enabled.

- `_dynamic-runner-template` — workflow_call, None run(s), last None
- `_schedule-fields` — workflow_call, None run(s), last None
- `algorithm-competition-refresh` — schedule, 1 run(s), last 2026-12-06T10:43:46Z
- `alpha-weekly-validation` — schedule, 1 run(s), last 2026-12-07T06:46:16Z
- `audit3-evidence` — schedule, 1 run(s), last 2026-12-07T05:43:44Z
- `backup-verify` — schedule, None run(s), last 2026-11-26T08:24:14Z
- `battleground-mass-backtest` — workflow_dispatch, None run(s), last 2026-11-26T08:24:21Z
- `beta-portfolio-refresh` — schedule, 1 run(s), last 2026-12-01T06:34:56Z
- `bt-backtest-trades-sync` — schedule, 1 run(s), last 2026-12-06T04:28:25Z
- `cftc-cot-refresh` — schedule, 1 run(s), last 2026-12-05T12:38:01Z
- `db-credentials-test` — workflow_dispatch, None run(s), last 2026-11-26T05:45:38Z
- `deploy-alpha-dashboard` — push, 1 run(s), last 2026-12-08T21:24:31Z
- `deploy-bestiejob-page` — workflow_dispatch, None run(s), last 2026-11-26T08:25:05Z
- `deploy-fc-api-env-godaddy` — workflow_dispatch, None run(s), last 2026-11-26T08:25:07Z
- `deploy-fc-api-hotfix` — workflow_dispatch, None run(s), last 2026-11-26T08:25:10Z
- `deploy-fc-frontend` — push, 1 run(s), last 2026-12-08T21:24:31Z
- `deploy-friendtracker` — push, 1 run(s), last 2026-12-08T21:24:31Z
- `deploy-movieshows2` — workflow_dispatch, None run(s), last 2026-11-26T08:03:57Z
- `deploy-movieshows3-hotfix` — workflow_dispatch, None run(s), last 2026-11-26T07:45:03Z
- `feature-stability-check` — schedule, 1 run(s), last 2026-12-07T06:46:19Z
- `fetch-movies` — workflow_dispatch, None run(s), last 2026-11-26T07:43:43Z
- `fix-ghost-cards` — workflow_dispatch, None run(s), last 2026-11-26T08:26:28Z
- `genome-evolution` — schedule, 1 run(s), last 2026-12-06T06:49:32Z
- `gha-scan-job` — workflow_call, None run(s), last None
- `h004-backtest` — schedule, 1 run(s), last 2026-12-07T06:34:24Z
- `h103-forward-logger` — schedule, 1 run(s), last 2026-12-01T14:34:12Z
- `insider-trades-refresh` — schedule, 1 run(s), last 2026-12-07T12:09:48Z
- `mercury2-retrain` — schedule, 1 run(s), last 2026-12-06T02:38:32Z
- `ml-monthly-retrain` — schedule, 1 run(s), last 2026-12-01T04:57:37Z
- `monthly-calibrator-refit` — schedule, 1 run(s), last 2026-12-01T07:48:25Z
- `monthly-tournament` — schedule, 1 run(s), last 2026-12-01T07:07:14Z
- `mutation-analysis-report` — schedule, 1 run(s), last 2026-12-07T06:36:23Z
- `mysql_dedup_fix` — workflow_dispatch, None run(s), last 2026-11-26T08:26:57Z
- `ops-ftp-docroot-probe` — workflow_dispatch, None run(s), last 2026-11-26T09:37:40Z
- `ops-ftp-docroot-test` — workflow_dispatch, None run(s), last 2026-11-26T19:21:10Z
- `ops-ftp-locate` — workflow_dispatch, None run(s), last 2026-11-26T09:46:52Z
- `ops-ftp-matrix` — workflow_dispatch, None run(s), last 2026-11-26T09:39:45Z
- `ops-ftp-names` — workflow_dispatch, None run(s), last 2026-11-26T19:28:33Z
- `ops-ftp-php-test` — workflow_dispatch, None run(s), last 2026-11-26T19:24:54Z
- `ops-htaccess-audit` — workflow_dispatch, None run(s), last 2026-11-26T19:31:49Z
- `overnight-mutations` — schedule, 1 run(s), last 2026-12-05T02:56:37Z
- `peer-claim-verification` — schedule, 1 run(s), last 2026-12-07T06:45:11Z
- `poc-picks-checkpoint` — schedule, None run(s), last 2026-11-26T08:27:31Z
- `pod-equity-breakout-emit` — workflow_dispatch, None run(s), last 2026-11-27T01:41:11Z
- `queue-reaper-selftest` — workflow_dispatch, 1 run(s), last 2026-12-08T05:20:53Z
- `real_2hour_challenge` — workflow_dispatch, None run(s), last 2026-11-26T08:27:44Z
- `research-orchestrator` — schedule, 1 run(s), last 2026-12-05T06:36:27Z
- `resolver-step5-6-backfill` — workflow_dispatch, None run(s), last 2026-11-26T02:13:01Z
- `resolver-step7-apply` — workflow_dispatch, None run(s), last None
- `riseoftheclaw-weekly-backtest` — schedule, 1 run(s), last 2026-12-06T03:42:05Z
- `runner-smoke-test-linux` — workflow_dispatch, None run(s), last 2026-11-26T22:56:06Z
- `secret-rotation-check` — schedule, 1 run(s), last 2026-12-08T13:51:32Z
- `secret-rotation-reminder` — schedule, 1 run(s), last 2026-12-01T09:23:36Z
- `simulation-picks-resolver` — schedule, 1 run(s), last 2026-12-05T23:32:43Z
- `stale-branch-cleanup` — schedule, 1 run(s), last 2026-12-07T06:52:07Z
- `strategy-performance-no-regression` — pull_request, None run(s), last 2026-05-27T20:09:22Z
- `strategy-tribunal` — schedule, 1 run(s), last 2026-12-04T14:57:14Z
- `taste-profile-scan` — schedule, 1 run(s), last 2026-12-06T03:43:59Z
- `test-fast` — workflow_dispatch, None run(s), last 2026-11-26T08:28:50Z
- `torontoevent-algorithm-refresh` — schedule, 1 run(s), last 2026-12-06T11:00:18Z
- `torontoevent-deploy-live-monitor` — push, 1 run(s), last 2026-12-08T21:24:31Z
- `value_resolver_quarterly` — schedule, None run(s), last 2026-11-26T08:29:06Z
- `value_screener_weekly` — schedule, 1 run(s), last 2026-12-07T06:48:41Z
- `walk-forward-backtest` — schedule, 1 run(s), last 2026-12-06T08:20:33Z
- `weekly-filter` — schedule, 1 run(s), last 2026-12-07T06:30:36Z
- `weekly-scorecard` — schedule, 1 run(s), last 2026-12-07T06:38:43Z
- `weekly-strategy-scorecard` — schedule, 1 run(s), last 2026-12-06T00:38:18Z
- `weekly_score_quartile_spread` — schedule, 1 run(s), last 2026-12-07T14:51:44Z
- `won-pnl-contradiction-backfill` — workflow_dispatch, 1 run(s), last 2026-12-07T12:13:10Z

## Financial / audit-feeding workflows (141)

| Workflow | Feeds | Runs | Minutes | Fail% | Live |
|---|---|---|---|---|---|
| `ci-tests` | dashboard_data.json | 849 | 14106.0 | 60.73 | active |
| `copy-trader-intelligence` | — | 252 | 6750.0 | 2.13 | active |
| `alpha-engine-fast` | — | 206 | 6103.0 | 0.0 | active |
| `audit-dashboard` | dashboard_data.json, audit2_forward.json | 76 | 5649.0 | 27.27 | active |
| `alpha-engine-live` | — | 106 | 5620.0 | 0.0 | active |
| `gainer-predictor` | — | 374 | 5291.0 | 0.0 | active |
| `dynamic-alpha-engine` | — | 97 | 3205.0 | 0.0 | active |
| `polymarket-signals` | — | 380 | 2768.0 | 0.0 | active |
| `qa-market-validation` | — | 222 | 2177.0 | 11.11 | active |
| `deploy-riseoftheclaw` | dashboard_data.json | 393 | 1693.0 | 1.08 | active |
| `live_spike_trading` | — | 97 | 1459.0 | 0.0 | active |
| `copy-trader-forward-test` | — | 193 | 1384.0 | 0.0 | active |
| `signal-engine` | — | 388 | 1376.0 | 0.0 | active |
| `crypto-intraday-sim` | — | 377 | 957.0 | 3.26 | active |
| `enhanced-ml-crypto` | — | 139 | 893.0 | 0.0 | active |
| `claudes-test-portfolios` | — | 386 | 875.0 | 0.0 | active |
| `torontoevent-backtest-and-deploy` | dashboard_data.json | 207 | 809.0 | 0.0 | active |
| `alpha-gainer-capture` | — | 379 | 789.0 | 0.0 | active |
| `picks-now-live-pnl` | — | 191 | 775.0 | 0.0 | active |
| `claude-gainer-short-term` | — | 379 | 749.0 | 0.0 | active |
| `signal-recorder` | — | 202 | 749.0 | 0.0 | active |
| `tribunal-runtime-gate` | dashboard_data.json | 706 | 743.0 | 0.0 | active |
| `mysql-trading-sync` | — | 191 | 711.0 | 0.0 | active |
| `portfolio-trackers` | — | 195 | 681.0 | 4.17 | active |
| `claude-gainer-ml-live` | — | 378 | 680.0 | 0.0 | active |
| `ueps-pick-runner` | — | 49 | 636.0 | 0.0 | active |
| `momentum-catcher` | — | 379 | 623.0 | 0.0 | active |
| `forward-signal-scanner` | — | 98 | 616.0 | 0.0 | active |
| `sustained-gainer-scan` | — | 379 | 611.0 | 0.0 | active |
| `signal-integrator` | — | 192 | 451.0 | 0.0 | active |
| `deploy-findcryptopairs-ftp` | — | 403 | 433.0 | 0.0 | active |
| `luxalgo-signals` | — | 193 | 403.0 | 0.0 | active |
| `alpha-quant-stack` | — | 379 | 402.0 | 0.0 | active |
| `crypto-test-portfolios` | — | 50 | 398.0 | 0.0 | active |
| `signal-quality-monitor` | — | 192 | 383.0 | 0.0 | active |
| `signal_tracking` | — | 104 | 371.0 | 0.0 | active |
| `validation-gates` | dashboard_data.json | 81 | 371.0 | 0.0 | active |
| `picks-now-refresh` | — | 24 | 365.0 | 0.0 | active |
| `crypto-ohlcv-refresh` | — | 48 | 360.0 | 0.0 | active |
| `prediction-market-agents` | — | 97 | 356.0 | 0.0 | active |
| `recommended-portfolio` | — | 192 | 327.0 | 0.0 | active |
| `market_beating` | — | 100 | 313.0 | 0.0 | active |
| `crypto-ml-tracker` | — | 192 | 311.0 | 0.0 | active |
| `smart-picks-tracker` | — | 192 | 280.0 | 0.0 | active |
| `master-automation-scheduler` | consensus_output.json, master_picks_tracker.json | 249 | 275.0 | 3.17 | active |
| `portfolio-tracker` | — | 191 | 241.0 | 0.0 | active |
| `momentum-tracker` | — | 193 | 230.0 | 0.0 | active |
| `asterdex-paper-trading` | dashboard_data.json | 184 | 226.0 | 0.0 | active |
| `contested-pick-checker` | — | 192 | 225.0 | 0.0 | active |
| `dashboard-pick-trader` | — | 192 | 224.0 | 0.0 | active |

## Cron fire rate (computed from the expression)

| Fires/day | Workflow | Cron | Runs | Minutes | State |
|---|---|---|---|---|---|
| 96 | `crypto-winner-scan` | `*/15 * * * *` | 33 | 33.0 | active |
| 96 | `ml-battleground-c` | `12,27,42,57 * * * *` | None | None | not_in_actions |
| 96 | `sports-data-snapshots` | `59,14,29,44 * * * *` | None | None | disabled_manually |
| 96 | `tv-paper-tpsl-watchdog` | `26,41,56,11 * * * *` | 700 | 701.0 | active |
| 48 | `alpha-gainer-capture` | `40,10 * * * *` | 379 | 789.0 | active |
| 48 | `alpha-quant-stack` | `5,35 * * * *` | 379 | 402.0 | active |
| 48 | `claude-gainer-ml-live` | `23,53 * * * *` | 378 | 680.0 | active |
| 48 | `claude-gainer-short-term` | `41,11 * * * *` | 379 | 749.0 | active |
| 48 | `claudes-test-portfolios` | `46,16 * * * *` | 386 | 875.0 | active |
| 48 | `cross-aggregator` | `31,1 * * * *` | 379 | 1344.0 | active |
| 48 | `crypto-intraday-sim` | `7,37 * * * *` | 377 | 957.0 | active |
| 48 | `deploy-riseoftheclaw` | `49,2 * * * *` | 393 | 1693.0 | active |
| 48 | `gainer-predictor` | `30,3 * * * *` | 374 | 5291.0 | active |
| 48 | `ml-battleground-abc-pilots` | `22,52 * * * *` | None | None | not_in_actions |
| 48 | `ml-battleground-b` | `7,37 * * * *` | None | None | not_in_actions |
| 48 | `momentum-catcher` | `42,12 * * * *` | 379 | 623.0 | active |
| 48 | `now-scanner` | `34,4 * * * *` | 378 | 1588.0 | active |
| 48 | `polymarket-signals` | `2,32 * * * *` | 380 | 2768.0 | active |
| 48 | `quan-engine-live` | `43,13 * * * *` | 384 | 1182.0 | active |
| 48 | `regime-terminal` | `36,6 * * * *` | 389 | 1248.0 | active |
| 48 | `signal-engine` | `39,9 * * * *` | 388 | 1376.0 | active |
| 48 | `sustained-gainer-scan` | `25,55 * * * *` | 379 | 611.0 | active |
| 48 | `winner-pattern-scanner` | `22,52 * * * *` | 379 | 777.0 | active |
| 24 | `actions-failure-guardian` | `19/30 * * * *` | 378 | 1161.0 | active |
| 24 | `alpha-engine-fast` | `3 * * * *` | 206 | 6103.0 | active |
| 24 | `analyst-tracker` | `28 * * * *` | 241 | 541.0 | active |
| 24 | `asterdex-paper-trading` | `12 * * * *` | 184 | 226.0 | active |
| 24 | `audit-hourly-update` | `19 * * * *` | 192 | 198.0 | active |
| 24 | `audit3-denylist-watchdog` | `45 * * * *` | 202 | 202.0 | active |
| 24 | `baby-strat-forward-paper` | `25 * * * *` | 199 | 4009.0 | active |

## Most frequent (by runs)

| Workflow | Runs | Minutes | Avg | Event |
|---|---|---|---|---|
| `meme-scanner-v2` | 1174 | 1205.0 | 1.0 | schedule |
| `no-stale-db-passwords` | 1072 | 1090.0 | 1.0 | pull_request |
| `deploy-competition-to-site` | 1013 | 1454.0 | 1.4 | workflow_run |
| `ci` | 895 | 2029.0 | 2.3 | push |
| `ci-tests` | 849 | 14106.0 | 16.6 | pull_request |
| `workflow-lint` | 808 | 818.0 | 1.0 | pull_request |
| `protected-path-guard` | 779 | 1102.0 | 1.4 | pull_request |
| `conflict-marker-check` | 733 | 753.0 | 1.0 | pull_request |
| `realtime-challenge` | 711 | 747.0 | 1.1 | schedule |
| `tribunal-runtime-gate` | 706 | 743.0 | 1.1 | pull_request |
| `tv-paper-tpsl-watchdog` | 700 | 701.0 | 1.0 | schedule |
| `secret-scan` | 677 | 1627.0 | 2.4 | schedule |
| `torontoevent-deploy-riseoftheclaw` | 641 | 2833.0 | 4.4 | schedule |
| `db-password-leak-guard` | 590 | 598.0 | 1.0 | pull_request |
| `panel-filename-guard` | 512 | 673.0 | 1.3 | pull_request |
| `deploy-findcryptopairs-ftp` | 403 | 433.0 | 1.1 | schedule |
| `multi-asset-scanner` | 395 | 1016.0 | 2.6 | schedule |
| `deploy-riseoftheclaw` | 393 | 1693.0 | 4.3 | schedule |
| `regime-terminal` | 389 | 1248.0 | 3.2 | schedule |
| `signal-engine` | 388 | 1376.0 | 3.5 | schedule |
| `claudes-test-portfolios` | 386 | 875.0 | 2.3 | schedule |
| `quan-engine-live` | 384 | 1182.0 | 3.1 | schedule |
| `polymarket-signals` | 380 | 2768.0 | 7.3 | schedule |
| `alpha-gainer-capture` | 379 | 789.0 | 2.1 | schedule |
| `alpha-quant-stack` | 379 | 402.0 | 1.1 | schedule |

## Most expensive (by minutes)

| Workflow | Minutes | Runs | Avg | Event |
|---|---|---|---|---|
| `ci-tests` | 14106.0 | 849 | 16.6 | pull_request |
| `copy-trader-intelligence` | 6750.0 | 252 | 26.8 | schedule |
| `alpha-engine-fast` | 6103.0 | 206 | 29.6 | schedule |
| `audit-dashboard` | 5649.0 | 76 | 74.3 | schedule |
| `alpha-engine-live` | 5620.0 | 106 | 53.0 | schedule |
| `gainer-predictor` | 5291.0 | 374 | 14.1 | schedule |
| `baby-strat-forward-paper` | 4009.0 | 199 | 20.1 | schedule |
| `dynamic-alpha-engine` | 3205.0 | 97 | 33.0 | schedule |
| `torontoevent-deploy-riseoftheclaw` | 2833.0 | 641 | 4.4 | schedule |
| `polymarket-signals` | 2768.0 | 380 | 7.3 | schedule |
| `qa-market-validation` | 2177.0 | 222 | 9.8 | schedule |
| `ci` | 2029.0 | 895 | 2.3 | push |
| `genome-daily-pipeline` | 1947.0 | 75 | 26.0 | schedule |
| `darwin-evolution` | 1800.0 | 192 | 9.4 | schedule |
| `deploy-riseoftheclaw` | 1693.0 | 393 | 4.3 | schedule |
| `secret-scan` | 1627.0 | 677 | 2.4 | schedule |
| `now-scanner` | 1588.0 | 378 | 4.2 | schedule |
| `live_spike_trading` | 1459.0 | 97 | 15.0 | schedule |
| `deploy-competition-to-site` | 1454.0 | 1013 | 1.4 | workflow_run |
| `copy-trader-forward-test` | 1384.0 | 193 | 7.2 | schedule |
| `signal-engine` | 1376.0 | 388 | 3.5 | schedule |
| `cross-aggregator` | 1344.0 | 379 | 3.5 | schedule |
| `regime-terminal` | 1248.0 | 389 | 3.2 | schedule |
| `outcome-resolver` | 1210.0 | 197 | 6.1 | schedule |
| `meme-scanner-v2` | 1205.0 | 1174 | 1.0 | schedule |

## Rules applied

- **Disabled non-scheduled**: no runtime cost; keep disabled unless it is the only path to a needed artefact.
- **Branch-only (dark)**: green there does not describe `main`; merge or delete, do not count as main health.
- **Open PRs**: `pull_request` workflows run on the PR head; they need review/merge, not a push to main.
- **Financial**: value is only real if the output is consumed (audit feed) and the picks survive forward testing.
- **Frequency**: reduce when runs >> downstream change rate (e.g. hourly producer feeding a 3-hourly page).
