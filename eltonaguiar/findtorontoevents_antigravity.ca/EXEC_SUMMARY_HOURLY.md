# Executive summary - full workflow coverage (2026-12-24T04:24Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 19
- scheduled `actions-failure-guardian.yml` PENDING run 51508737152 IN_PROGRESS
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51507310319 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51507863539 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51507750929 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `blacklist-reconciler.yml` PENDING run 51508793855 IN_PROGRESS
- scheduled `ci-tests.yml` PENDING run 51508424280 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51507124336 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51507495120 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51507870271 IN_PROGRESS
- scheduled `picks-now-live-pnl.yml` PENDING run 51508899508 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51507936072 IN_PROGRESS
- scheduled `signal-integrator.yml` PENDING run 51508599037 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51508785441 IN_PROGRESS
- scheduled `torontoevent-goldmine-tracker.yml` RED run 51476985183 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 404 |
| RED | 4 |
| PENDING | 13 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **423 of 443** (green, or non-green with an established cause). Still needing a log read: **20**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 2 - alpha-engine-live.yml, hindsight-learner.yml
- newly pending: 10

## Active scheduled workflows needing attention: 18 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| PENDING | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `blacklist-reconciler.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=IN_PROGRESS run=51508737152
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51507310319
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51507863539
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51507750929
- `blacklist-reconciler.yml` owner=unassigned latest=IN_PROGRESS run=51508793855
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51508424280
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51507124336
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51507495120
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51507870271
- `picks-now-live-pnl.yml` owner=unassigned latest=IN_PROGRESS run=51508899508
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51507936072
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51508599037
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-goldmine-tracker.yml` owner=unassigned latest=FAILURE run=51476985183

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T00:51:56Z `torontoevent-goldmine-tracker.yml` run 51476985183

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
