# Scheduled + active unique workflow review - accuracy snapshot 2026-12-09

Scheduled active = 334; non-scheduled active unique = 55; claims=346.
Rule: verdicts conflict + not `STABLE`; evidence present in repo doesn't equal full live log review; no fabricated runs.

## Counts
- masked_scheduled_actual: 218
- failure_scheduled: 103
- skipped_scheduled: 10
- long_run_scheduled: 9
- wasted100_scheduled: 7
- cancel_in_progress_scheduled: 31
- pip_install_no_cache_scheduled: 162
- claims_failish_scheduled: 88

## Scheduled top defects
| workflow | verdict | claim | masked | failure | skipped | avg min | wasted min | cancel | cache pip | note |
|---|---|---|---|---|---|---|---|---|---|---|
| genome-daily-pipeline | SILENT_FAILURE | RED | True | True | False | 26.0 | 253.9 | False | True | re-read 48371911012 (2026-12-09T18:17Z, schedule, main, SUCC |
| hc-parity | RED | RED | True | True | False | 1.0 | 3.6 | False | False | run 47860290193: '[hc-parity] picks=3500 divergent=1 js=0.15 |
| worldclass-intelligence | SILENT_FAILURE | SILENT_FAILURE | True | True | False | 4.9 | 0 | True | True | confirmed 48292246878 (2026-12-09T11:31Z): computes regimes/ |
| torontoevent-deploy-riseoftheclaw | RED | RED | True | True | False | 4.4 | 0 | True | True | run 48413935763: torontoevent.net FTP attempt 1/2/3 timed ou |
| ml-battleground-retrain | RED | RED | True | True | False | 2.0 | 0 | False | True | run 48229737040: 'Python 3.10 was not found' then 'ERROR: Co |
| crypto-intraday-sim | RED | RED | False | True | False | 2.5 | 31.2 | False | False | run 48412095589: '##[warning]commit/push budget 600s is spen |
| worldclass-pipeline | SILENT_FAILURE | SILENT_FAILURE | False | True | False | 11.8 | 0 | True | True | re-read 48157445404 (2026-12-08T20:45Z on main): logs '[util |
| obi-snapshot | RED | RED | False | True | False | 1.4 | 0 | False | False | run 48412215685: 'commit/push budget 360s exhausted before b |
| sign-coherence-gate | RED | RED | False | True | False | 1.8 | 0 | False | False | run 46578166289: FLIPS 1 > BASELINE 0 -> ##[error]Sign-flip  |
| copy-trader-intelligence | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 26.8 | 143.8 | False | False | local log 4308 lines (1 job log(s)), ##[error]_actual=0 exit |
| gha-job-census | GREEN_VERIFIED | SILENT_FAILURE | True | True | True | 1.0 | 1.0 | False | False | gh jobs: census=success, steps_failed=0 gh log 950 lines, ## |
| qa-market-validation | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 9.8 | 241.9 | False | True | gh jobs: QA Market Validation=success, steps_failed=0 gh log |
| regime-terminal | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 3.2 | 117.1 | False | True | 10 recent schedule runs all success; SAFE_PUSH_BUDGET_SEC=24 |
| coinglass-scanner | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 3.4 | 14.0 | False | False | in-parent batch review |
| master-automation-scheduler | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 1.1 | 8.7 | False | False | in-parent batch review |
| simulation-picks-resolver | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 1.0 | 0 | True | False | parallel review: recent runs success |
| strategy-exploration | GREEN_VERIFIED | RED | True | True | False | 37.6 | 0 | False | False | Cost defect remediated in PR #1727 (fetch-depth:1 + */12); l |
| gha-queue-audit | GREEN_VERIFIED | RED | True | True | False | 12.2 | 0 | True | False | parallel review: recent runs success |
| meme-scanner-v2 | SILENT_FAILURE |  | True | True | False | 1.0 | 0 | False | False | re-read 48395660326 (2026-12-09, main, success): prints 'Dat |
| torontoevent-rapid-validation | GREEN_VERIFIED | MASKED | True | True | False | 1.0 | 0 | True | False | in-parent batch review |
| alpha-engine-live | GREEN_VERIFIED | RED | True | True | False | 53.0 | 0 | False | True | Cost defect remediated on main; latest scheduled run 4826199 |
| deploy-riseoftheclaw | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 4.3 | 18.3 | False | True | in-parent batch review |
| dynamic-alpha-engine | GREEN_VERIFIED | RED | True | True | False | 33.0 | 0 | False | True | Cost defect remediated in PR #1727 (*/4 cadence + deps); lat |
| ai-model-portfolios-daily | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 5.0 | 0 | False | False | parallel review: recent runs success |
| baby-strat-forward-paper | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 20.1 | 0 | False | False | in-parent batch review |
| claude-gainer-tracker | SILENT_FAILURE |  | True | True | False | 2.6 | 0 | False | True | green runs contain '[ERROR] No training data available' + 'R |
| data-pipeline-test | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 5.1 | 0 | False | False | parallel review: recent runs success |
| forward-ledger-sync | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 2.0 | 0 | False | False | parallel review: recent runs success |
| forward-tracking-v2 | GREEN_VERIFIED | RED | True | True | False | 2.5 | 0 | False | False | parallel review: 5/5 success runs; evidence REVIEW.md |
| portfolio-trackers | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 3.5 | 28.4 | False | False | in-parent batch review |
| scrape-events | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 3.5 | 0 | False | False | parallel review: recent runs success |
| sec-edgar-fetch | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 1.0 | 0 | True | False | parallel review: recent runs success |
| tv-paper-tpsl-watchdog | BY_DESIGN | INSUFFICIENT_EVIDENCE | True | False | True | 1.0 | 0 | True | False | re-read 48396217457 (2026-12-09T20:18Z): 'No positions snaps |
| value_screener_weekly | GREEN_VERIFIED | MASKED | True | True | False | 13.0 | 0 | False | False | parallel review: recent runs success |
| weekly-strategy-scorecard | GREEN_VERIFIED | PARTIAL_PUBLISH | True | True | False | 6.0 | 0 | False | False | parallel review: recent runs success |
| ab_analysis | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 2.0 | 0 | False | False | parallel review: recent runs success |
| claudes-test-portfolios | GREEN_VERIFIED | RED | True | True | False | 2.3 | 0 | False | False | in-parent batch review |
| cross-db-audit | SILENT_FAILURE |  | False | True | False | 1.0 | 0 | True | False | green run but a large inconsistency is only reported: 'Orpha |
| dashboard-pick-trader | GREEN_VERIFIED | SILENT_FAILURE | True | True | False | 1.2 | 0 | False | False | Post-merge verified after PR #1671; latest scheduled run 482 |
| forward-benchmark-ledger | GREEN_VERIFIED | RED | True | True | False | 3.1 | 0 | False | False | local log 1958 lines (1 job log(s)), ##[error]_actual=0 exit |

## Active non-scheduled unique top defects
| workflow | trigger | verdict | claim | masked | failure | skipped | avg min | wasted min |
|---|---|---|---|---|---|---|---|---|
| deploy-php-snapshot | workflow_dispatch | RED |  | False | True | False | 0 | 0 |
| verification-tests | pull_request | GREEN_VERIFIED |  | True | False | False | 1.7 | 3.3 |
| quant-auditor-fast-pr | pull_request | GREEN_VERIFIED |  | True | False | False | 1.0 | 0 |
| wsl-runner-manager | workflow_dispatch | BY_DESIGN |  | False | False | True | 1.0 | 4.0 |
| walkforward-gate | pull_request | GREEN_VERIFIED |  | True | False | False | 2.3 | 0 |
| no-stale-db-passwords | pull_request | GREEN_VERIFIED |  | True | False | False | 1.0 | 0 |
| db-password-leak-guard | pull_request | GREEN_VERIFIED |  | True | False | False | 1.0 | 0 |
| prereg-denominator-guard | pull_request | GREEN_VERIFIED |  | False | True | False | 0 | 0 |
| protected-path-guard | pull_request | GREEN_VERIFIED |  | True | False | False | 1.4 | 47.7 |
| runner-smoke-test-linux | workflow_dispatch | GREEN_VERIFIED |  | True | False | False | 0 | 0 |
| validation-gates | pull_request | GREEN_VERIFIED |  | True | False | False | 4.6 | 0 |
| deploy-alpha-dashboard | push | GREEN_VERIFIED |  | True | False | False | 1.0 | 0 |
| deploy-competition-to-site | workflow_run | GREEN_VERIFIED |  | True | False | False | 1.4 | 0 |
| deploy-fc-frontend | push | GREEN_VERIFIED |  | True | False | False | 1.0 | 0 |
| deploy-friendtracker | push | GREEN_VERIFIED |  | True | False | False | 2.0 | 0 |
| deploy-fte-events-json | workflow_run | GREEN_VERIFIED |  | True | False | False | 1.0 | 0 |
| deploy-fte-integrations | push | GREEN_VERIFIED |  | False | True | False | 1.0 | 0 |
| torontoevent-deploy-live-monitor | push | GREEN_VERIFIED |  | True | False | False | 2.0 | 0 |
| workflow-lint | pull_request | GREEN_VERIFIED |  | False | False | False | 1.0 | 125.6 |
| dispatch-registry-changed | push | GREEN_VERIFIED |  | True | False | False | 1.0 | 0 |
| guard-ops-workflows | push | GREEN_VERIFIED |  | True | False | False | 3.0 | 0 |
| ops-htaccess-audit | workflow_dispatch | GREEN_VERIFIED |  | True | False | False | 0 | 0 |
| runner-smoke-test | workflow_dispatch | GREEN_VERIFIED |  | True | False | False | 1.8 | 0 |
| panel-filename-guard | pull_request | GREEN_VERIFIED |  | False | False | False | 1.3 | 30.4 |
| bestiejob-page-qa | pull_request | GREEN_VERIFIED |  | False | False | False | 1.1 | 0 |
| ci | push | GREEN_VERIFIED | GREEN_VERIFIED | False | False | False | 2.3 | 11.4 |
| masking-policy-lint | pull_request | GREEN_VERIFIED |  | False | False | False | 1.0 | 0 |
| money-ready-registry-gate | pull_request | GREEN_VERIFIED |  | False | False | False | 1.4 | 0 |
| php52-compat-lint | pull_request | GREEN_VERIFIED |  | False | False | False | 1.0 | 0 |
| workflow-pythonpath-guard | pull_request | GREEN_VERIFIED |  | False | False | False | 0 | 0 |
| f821-gate | pull_request | GREEN_VERIFIED |  | False | False | False | 1.0 | 0 |
| ueps_smoke_tests | pull_request | GREEN_VERIFIED |  | False | False | False | 3.3 | 0 |
| gha-scan-job | workflow_call | BY_DESIGN |  | False | False | False | 0 | 0 |
| strategy-performance-no-regression | pull_request | GREEN_VERIFIED |  | False | False | False | 0 | 0 |
| conflict-marker-check | pull_request | GREEN_VERIFIED |  | False | False | False | 1.0 | 0 |
| hypothesis-registry-guard | pull_request | GREEN_VERIFIED |  | False | False | False | 1.0 | 0 |
| php52-gate | pull_request | GREEN_VERIFIED |  | False | False | False | 1.0 | 0 |
| tribunal-runtime-gate | pull_request | GREEN_VERIFIED |  | False | False | False | 1.1 | 0 |
| _dynamic-runner-template | workflow_call | BY_DESIGN |  | False | False | False | 0 | 0 |
| copilot | unknown | BY_DESIGN |  | False | False | False | 0 | 0 |

## Cache findings: pip install + no `cache: pip` (scheduled sample full list in JSON)
- hc-parity
- crypto-intraday-sim
- obi-snapshot
- sign-coherence-gate
- copy-trader-intelligence
- coinglass-scanner
- master-automation-scheduler
- simulation-picks-resolver
- strategy-exploration
- gha-queue-audit
- meme-scanner-v2
- ai-model-portfolios-daily
- baby-strat-forward-paper
- data-pipeline-test
- forward-ledger-sync
- forward-tracking-v2
- scrape-events
- value_screener_weekly
- weekly-strategy-scorecard
- ab_analysis
- cross-db-audit
- dashboard-pick-trader
- forward-benchmark-ledger
- forward-observations-ingest
- fx-cost-overlap
- quant-auditor-deep-nightly
- signal-quality-monitor
- statistical_validation
- swing_screener_daily
- gha-quality-framework
- ml-health-monitor
- actions-failure-guardian
- audit-hourly-update
- daily_runs
- equities-agent
- etf-agent
- etf-trend-forward-month-end
- futures-agent
- honest-kill-switch
- smart-money-tracker
- strategy-health-report
- weekly-filter
- conviction-picks
- forex-agent
- hyro-bridge-regen
- ci-tests
- commodities-agent
- crypto-smart-picks
- walk-forward-backtest
- automated-reporting

Machine readable: `SCHEDULED_ACTIVE_UNIQUE_REVIEW_2026_12_09.json`.
