# Executive summary - full workflow coverage (2026-12-24T05:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 15
- scheduled `ab_analysis.yml` PENDING run 51516800974 IN_PROGRESS
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-live.yml` PENDING run 51509303310 IN_PROGRESS
- scheduled `analyst-tracker.yml` CANCELLED run 51507863539 CANCELLED
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `ci-tests.yml` RED run 51508424280 FAILURE
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51515561390 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51516280707 IN_PROGRESS
- scheduled `proven-strategies-scanner.yml` CANCELLED run 51512921545 CANCELLED
- scheduled `qa-market-validation.yml` PENDING run 51515161023 IN_PROGRESS
- scheduled `signal-integrator.yml` PENDING run 51516983310 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-goldmine-tracker.yml` RED run 51476985183 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 408 |
| RED | 5 |
| PENDING | 6 |
| SKIPPED | 1 |
| CANCELLED | 7 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **426 of 443** (green, or non-green with an established cause). Still needing a log read: **17**.

## Changes since the previous check

- new RED: 1 - ci-tests.yml
- turned GREEN: 9 - actions-failure-guardian.yml, alpha-engine-fast.yml, audit-dashboard.yml, blacklist-reconciler.yml, live_spike_trading.yml, master-automation-scheduler.yml, picks-now-live-pnl.yml, quan-engine-live.yml
- newly pending: 4

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| PENDING | `ab_analysis.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `analyst-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `proven-strategies-scanner.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ab_analysis.yml` owner=unassigned latest=IN_PROGRESS run=51516800974
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51509303310
- `analyst-tracker.yml` owner=unassigned latest=CANCELLED run=51507863539
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51508424280
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51515561390
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51516280707
- `proven-strategies-scanner.yml` owner=unassigned latest=CANCELLED run=51512921545
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51515161023
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51516983310
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-goldmine-tracker.yml` owner=unassigned latest=FAILURE run=51476985183

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T00:51:56Z `torontoevent-goldmine-tracker.yml` run 51476985183
- 2026-12-24T04:22:10Z `ci-tests.yml` run 51508424280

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
