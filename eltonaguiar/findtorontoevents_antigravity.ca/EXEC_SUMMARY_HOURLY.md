# Executive summary - full workflow coverage (2026-12-23T18:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 327; of those not green: 18
- scheduled `alpha-engine-fast.yml` PENDING run 51404134496 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51379385527 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `ci-tests.yml` RED run 51380403239 FAILURE
- scheduled `continuous-improvement-monitor.yml` PENDING run 51404663980 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51403843926 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51404036446 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51405014469 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51404192724 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51404451801 IN_PROGRESS
- scheduled `ml-feedback-loop.yml` PENDING run 51405454476 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51404913366 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51405005429 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `strategy-exploration.yml` RED run 51330924177 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-goldmine-tracker.yml` RED run 51404744557 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 404 |
| RED | 6 |
| PENDING | 10 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **423 of 443** (green, or non-green with an established cause). Still needing a log read: **20**.

## Changes since the previous check

- new RED: 1 - torontoevent-goldmine-tracker.yml
- turned GREEN: 4 - copy-trader-intelligence.yml, sidecar-status-update.yml, signal-integrator.yml, torontoevent-spike-scanner.yml
- newly pending: 9

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `ml-feedback-loop.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51404134496
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51379385527
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51380403239
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=51404663980
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51403843926
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51404036446
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51405014469
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51404192724
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=51404451801
- `ml-feedback-loop.yml` owner=unassigned latest=IN_PROGRESS run=51405454476
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51404913366
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51405005429
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=51330924177
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-goldmine-tracker.yml` owner=unassigned latest=FAILURE run=51404744557

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml, deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T00:41:44Z `statistical_validation.yml` run 51210797917
- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T12:21:22Z `strategy-exploration.yml` run 51330924177
- 2026-12-23T16:16:43Z `audit-dashboard.yml` run 51379385527
- 2026-12-23T16:21:23Z `ci-tests.yml` run 51380403239
- 2026-12-23T18:17:44Z `torontoevent-goldmine-tracker.yml` run 51404744557

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-goldmine-tracker.yml` run 51404744557 2026-12-23T18:17:44Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
