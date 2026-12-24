# Executive summary - full workflow coverage (2026-12-24T01:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 13
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-live.yml` PENDING run 51475263655 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51473938017 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `ci-tests.yml` RED run 51474571498 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51477796821 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51480155963 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51481001309 IN_PROGRESS
- scheduled `signal-integrator.yml` PENDING run 51481608758 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-goldmine-tracker.yml` RED run 51476985183 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 410 |
| RED | 5 |
| PENDING | 6 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **428 of 443** (green, or non-green with an established cause). Still needing a log read: **15**.

## Changes since the previous check

- new RED: 1 - torontoevent-goldmine-tracker.yml
- turned GREEN: 2 - clean-ledger-v2-rebuild.yml, strategy-exploration.yml
- newly pending: 6

## Active scheduled workflows needing attention: 13 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51475263655
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51473938017
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51474571498
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51477796821
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51480155963
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51481001309
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51481608758
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-goldmine-tracker.yml` owner=unassigned latest=FAILURE run=51476985183

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:36:34Z `ci-tests.yml` run 51474571498
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T00:51:56Z `torontoevent-goldmine-tracker.yml` run 51476985183

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `ci-tests.yml` run 51474571498 2026-12-24T00:36:34Z branch=main - class NEEDS_LOG
- `statistical_validation.yml` run 51475305554 2026-12-24T00:41:15Z branch=main - class REAL_DATA_GUARD
- `torontoevent-spike-scanner.yml` run 51475667267 2026-12-24T00:43:33Z branch=main - class RESTORED
- `torontoevent-goldmine-tracker.yml` run 51476985183 2026-12-24T00:51:56Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
