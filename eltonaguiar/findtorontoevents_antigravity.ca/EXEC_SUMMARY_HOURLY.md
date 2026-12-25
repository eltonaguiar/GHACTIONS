# Executive summary - full workflow coverage (2026-12-25T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 455 (405 active, 50 disabled). Reviewable: 451 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 323; of those not green: 20
- scheduled `alpha-engine-fast.yml` PENDING run 51708084532 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51708504526 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 51708297588 IN_PROGRESS
- scheduled `daily-feed-summary.yml` PENDING run 51707783387 QUEUED
- scheduled `db-sync-tmp-reaper.yml` PENDING run 51707797196 QUEUED
- scheduled `deploy-battleground-ftp.yml` PENDING run 51707141139 QUEUED
- scheduled `gainer-predictor.yml` PENDING run 51707949256 IN_PROGRESS
- scheduled `gha-quality-framework.yml` RED run 51694786220 FAILURE
- scheduled `hindsight-learner.yml` PENDING run 51708557386 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51708152270 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51708501767 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 51708524511 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51708494539 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51707511407 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51708579235 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `signal-quality-monitor.yml` PENDING run 51708525071 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51695814779 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-rapid-validation.yml` PENDING run 51705876730 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 399 |
| RED | 10 |
| PENDING | 19 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 3 |

End-to-end reviewed: **422 of 451** (green, or non-green with an established cause). Still needing a log read: **29**.

## Changes since the previous check

- new RED: 2 - auto-shutdown-monitor.yml, backtest-and-deploy.yml
- turned GREEN: 11 - actions-failure-guardian.yml, alpha-engine-live.yml, audit-dashboard.yml, copy-trader-forward-test.yml, mercury2-scan.yml, no-stale-db-passwords.yml, outcome-resolver.yml, panel-filename-guard.yml
- newly pending: 17

## Active scheduled workflows needing attention: 19 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `daily-feed-summary.yml` | NEEDS_LOG | - |
| PENDING | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| PENDING | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51708084532
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51708504526
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51708297588
- `daily-feed-summary.yml` owner=unassigned latest=QUEUED run=51707783387
- `db-sync-tmp-reaper.yml` owner=unassigned latest=QUEUED run=51707797196
- `deploy-battleground-ftp.yml` owner=unassigned latest=QUEUED run=51707141139
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=51683249846
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=QUEUED run=51708412213
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51707949256
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51708557386
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51708152270
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51708501767
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51708524511
- `ops-ftp-get.yml` owner=unassigned latest=FAILURE run=51666555590
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51708494539
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51707511407
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51708579235
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982

## Workflow class with an unresolved mechanism (needs runner access)

- 4 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, deploy-competition-to-site.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T21:03:17Z `ops-ftp-get.yml` run 51666555590
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-24T22:41:25Z `backtest-and-deploy.yml` run 51680140899
- 2026-12-24T22:41:25Z `torontoevent-backtest-and-deploy.yml` run 51680141188
- 2026-12-24T23:04:53Z `deploy-fc-api-hotfix.yml` run 51683249846
- 2026-12-25T00:33:43Z `gha-quality-framework.yml` run 51694786220
- 2026-12-25T00:41:38Z `statistical_validation.yml` run 51695814779

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-tmp-reaper.yml` run 51701633384 2026-12-25T01:26:24Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51703278981 2026-12-25T01:39:24Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51703864593 2026-12-25T01:43:57Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51704116758 2026-12-25T01:45:55Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51705181835 2026-12-25T01:54:26Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
