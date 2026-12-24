# Executive summary - full workflow coverage (2026-12-24T20:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 450 (400 active, 50 disabled). Reviewable: 446 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 287; of those not green: 22
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51659291163 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 51659786571 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51659942738 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51659784808 IN_PROGRESS
- scheduled `ci-tests.yml` PENDING run 51660499777 QUEUED
- scheduled `crypto-intraday-sim.yml` PENDING run 51659637484 IN_PROGRESS
- scheduled `crypto-test-portfolios.yml` CANCELLED run 51625176850 CANCELLED
- scheduled `crypto-winner-scan.yml` RED run 51641645660 FAILURE
- scheduled `deploy-health-watchdog.yml` RED run 51659677434 FAILURE
- scheduled `forward-observations-ingest.yml` RED run 51646137257 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51659113846 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51659375031 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51660365397 QUEUED
- scheduled `meme-scanner-v2.yml` RED run 51659619676 FAILURE
- scheduled `quan-engine-live.yml` PENDING run 51660032181 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 51660014827 IN_PROGRESS
- scheduled `signal-integrator.yml` PENDING run 51660693581 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 51659977343 IN_PROGRESS
- scheduled `ueps-pick-runner.yml` PENDING run 51663946826 IN_PROGRESS
- scheduled `worldclass-pipeline.yml` PENDING run 51664090004 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 354 |
| RED | 8 |
| PENDING | 20 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 13 |
| NEVER RAN | 3 |
| UNREADABLE | 42 |

End-to-end reviewed: **377 of 446** (green, or non-green with an established cause). Still needing a log read: **69**.

## Changes since the previous check

- new RED: 2 - deploy-findcryptopairs-ftp.yml, forward-observations-ingest.yml
- turned GREEN: 7 - genome-daily-pipeline.yml, gha-workflow-census.yml, hindsight-learner.yml, meta-strategy.yml, ml-battleground-retrain.yml, prediction-market-agents.yml, qa-market-validation.yml
- newly pending: 13

## Active scheduled workflows needing attention: 21 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `deploy-health-watchdog.yml` | NEEDS_LOG | - |
| RED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| RED | `meme-scanner-v2.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `ueps-pick-runner.yml` | NEEDS_LOG | - |
| PENDING | `worldclass-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `crypto-test-portfolios.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51659291163
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=51659786571
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51659942738
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51659784808
- `ci-tests.yml` owner=unassigned latest=QUEUED run=51660499777
- `ci.yml` owner=unassigned latest=QUEUED run=51660176594
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51659637484
- `crypto-test-portfolios.yml` owner=unassigned latest=CANCELLED run=51625176850
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51641645660
- `db-sync-bidirectional.yml` owner=unassigned latest=QUEUED run=51660664825
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51659791715
- `deploy-health-watchdog.yml` owner=unassigned latest=FAILURE run=51659677434
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `forward-observations-ingest.yml` owner=unassigned latest=FAILURE run=51646137257
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51659113846
- `live-cache-header-guard.yml` owner=unassigned latest= run=None
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51659375031
- `low-score-tracker.yml` owner=unassigned latest=QUEUED run=51660365397
- `meme-scanner-v2.yml` owner=unassigned latest=FAILURE run=51659619676
- `no-stale-db-passwords.yml` owner=unassigned latest=IN_PROGRESS run=51660176551
- `protected-path-guard.yml` owner=unassigned latest=IN_PROGRESS run=51660176399
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51660032181

## Workflow class with an unresolved mechanism (needs runner access)

- 3 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T18:13:50Z `crypto-winner-scan.yml` run 51641645660
- 2026-12-24T18:42:54Z `forward-observations-ingest.yml` run 51646137257
- 2026-12-24T20:14:22Z `meme-scanner-v2.yml` run 51659619676
- 2026-12-24T20:14:46Z `deploy-health-watchdog.yml` run 51659677434
- 2026-12-24T20:15:32Z `deploy-findcryptopairs-ftp.yml` run 51659791715

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `workflow-lint.yml` run 51650393017 2026-12-24T19:11:13Z branch=omp/ops-ftp-get - class NEEDS_LOG
- `workflow-lint.yml` run 51650396226 2026-12-24T19:11:14Z branch=omp/ops-ftp-get - class NEEDS_LOG
- `ci-tests.yml` run 51650396270 2026-12-24T19:11:14Z branch=omp/ops-ftp-get - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51650436050 2026-12-24T19:11:29Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51650598348 2026-12-24T19:12:33Z branch=main - class NEEDS_LOG
- `workflow-lint.yml` run 51650614079 2026-12-24T19:12:39Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51650715441 2026-12-24T19:13:20Z branch=fix/2637-sentinel-pr-guard-yaml - class NEEDS_LOG
- `ci-tests.yml` run 51650922627 2026-12-24T19:14:46Z branch=fix/watchdog-crash-page-reason - class NEEDS_LOG
- `workflow-lint.yml` run 51651192995 2026-12-24T19:16:34Z branch=fix/fc-list-state-diag - class NEEDS_LOG
- `ci-tests.yml` run 51651192965 2026-12-24T19:16:34Z branch=fix/fc-list-state-diag - class NEEDS_LOG
- `ci-tests.yml` run 51651802081 2026-12-24T19:20:40Z branch=main - class NEEDS_LOG
- `workflow-lint.yml` run 51651802087 2026-12-24T19:20:40Z branch=main - class NEEDS_LOG
- `actions-failure-guardian.yml` run 51652015901 2026-12-24T19:22:07Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51652022740 2026-12-24T19:22:10Z branch=fix/atr-pick-timestamp-ordering - class NEEDS_LOG
- `ci-tests.yml` run 51652149503 2026-12-24T19:23:00Z branch=fc/2026-12-24-audit-export-orphan - class NEEDS_LOG
- `workflow-lint.yml` run 51652149420 2026-12-24T19:23:00Z branch=fc/2026-12-24-audit-export-orphan - class NEEDS_LOG
- `ci-tests.yml` run 51652303314 2026-12-24T19:24:03Z branch=fix/2637-sentinel-pr-guard-yaml - class NEEDS_LOG
- `workflow-lint.yml` run 51652829965 2026-12-24T19:27:40Z branch=fix/fc-list-state-diag - class NEEDS_LOG
- `workflow-lint.yml` run 51652834788 2026-12-24T19:27:42Z branch=fix/fc-list-state-diag - class NEEDS_LOG
- `ci-tests.yml` run 51652834796 2026-12-24T19:27:42Z branch=fix/fc-list-state-diag - class NEEDS_LOG
- `workflow-lint.yml` run 51653082884 2026-12-24T19:29:27Z branch=fc/2026-12-24-audit-export-orphan - class NEEDS_LOG
- `ci-tests.yml` run 51653083067 2026-12-24T19:29:27Z branch=fc/2026-12-24-audit-export-orphan - class NEEDS_LOG
- `workflow-lint.yml` run 51653357047 2026-12-24T19:31:13Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51653393950 2026-12-24T19:31:28Z branch=main - class NEEDS_LOG
- `workflow-lint.yml` run 51654203650 2026-12-24T19:36:58Z branch=omp/db-sync-poison-table - class NEEDS_LOG
- `workflow-lint.yml` run 51655095265 2026-12-24T19:43:10Z branch=fix/db-sync-fastcgi-outage-wait - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51656283339 2026-12-24T19:51:22Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51656484521 2026-12-24T19:52:47Z branch=main - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51656621518 2026-12-24T19:53:44Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51657091584 2026-12-24T19:57:04Z branch=main - class WS_CLASS
- `secret-rotation-check.yml` run 51657293471 2026-12-24T19:58:33Z branch=fix/db-password-rotation - class NEEDS_LOG
- `secret-rotation-check.yml` run 51658390704 2026-12-24T20:05:57Z branch=verify/secret-rotation-gate - class NEEDS_LOG
- `ci.yml` run 51658568988 2026-12-24T20:07:11Z branch=main - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51658569066 2026-12-24T20:07:11Z branch=main - class NEEDS_LOG
- `ci.yml` run 51658675902 2026-12-24T20:07:54Z branch=main - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51658676022 2026-12-24T20:07:54Z branch=main - class NEEDS_LOG
- `backtest-and-deploy.yml` run 51658675856 2026-12-24T20:07:54Z branch=main - class WS_CLASS
- `ci-tests.yml` run 51658728743 2026-12-24T20:08:17Z branch=fix/fc-diag-deploy-verification - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51658849577 2026-12-24T20:09:08Z branch=fix/fc-diag-deploy-verification - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51658867671 2026-12-24T20:09:16Z branch=omp/fc-api-sync-log-deploy - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51659083300 2026-12-24T20:10:44Z branch=fix/fc-diag-deploy-verification - class NEEDS_LOG
- `workflow-lint.yml` run 51659203928 2026-12-24T20:11:33Z branch=fix/concurrency-mirror-site-queue-max - class NEEDS_LOG
- `workflow-lint.yml` run 51659215636 2026-12-24T20:11:38Z branch=fix/concurrency-mirror-site-queue-max - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51659317831 2026-12-24T20:12:18Z branch=fix/fc-diag-deploy-verification - class NEEDS_LOG
- `ci.yml` run 51659566449 2026-12-24T20:14:01Z branch=main - class NEEDS_LOG
- `protected-path-guard.yml` run 51659600106 2026-12-24T20:14:14Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51659619676 2026-12-24T20:14:22Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51659677434 2026-12-24T20:14:46Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51659676813 2026-12-24T20:14:46Z branch=fix/fc-diag-deploy-verification - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51659791715 2026-12-24T20:15:32Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
