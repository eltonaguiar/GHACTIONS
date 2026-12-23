# Executive summary - full workflow coverage (2026-12-23T16:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 12
- scheduled `analyst-tracker.yml` PENDING run 51379584455 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51379385527 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51378540504 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51379648359 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51377948418 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51379677313 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `strategy-exploration.yml` RED run 51330924177 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 51380355177 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 411 |
| RED | 3 |
| PENDING | 7 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **429 of 443** (green, or non-green with an established cause). Still needing a log read: **14**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 4 - alpha-engine-live.yml, genome-daily-pipeline.yml, gha-log-archive.yml, signal-integrator.yml
- newly pending: 6

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51379584455
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51379385527
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51378540504
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51379648359
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51377948418
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51379677313
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=51330924177
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51380355177

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T00:41:44Z `statistical_validation.yml` run 51210797917
- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T12:21:22Z `strategy-exploration.yml` run 51330924177

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- none

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
