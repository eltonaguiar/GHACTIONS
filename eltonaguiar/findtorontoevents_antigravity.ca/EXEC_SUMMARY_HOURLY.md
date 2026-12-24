# Executive summary - full workflow coverage (2026-12-24T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 26
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51489968868 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 51490343668 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51490512908 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51473938017 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `ci-tests.yml` RED run 51474571498 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 51490286992 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `dynamic-universe.yml` PENDING run 51490456739 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51489780221 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51490567577 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51490062037 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51490492292 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51490262185 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 51490520428 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51490492856 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51489308522 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51490577827 IN_PROGRESS
- scheduled `signal-engine.yml` PENDING run 51490245497 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 51490497740 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 51489971038 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-goldmine-tracker.yml` RED run 51476985183 FAILURE
- scheduled `torontoevent-spike-scanner.yml` PENDING run 51488684908 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 397 |
| RED | 5 |
| PENDING | 19 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **416 of 443** (green, or non-green with an established cause). Still needing a log read: **27**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 3 - alpha-engine-live.yml, copy-trader-intelligence.yml, signal-integrator.yml
- newly pending: 16

## Active scheduled workflows needing attention: 24 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51489968868
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=51490343668
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51490512908
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51473938017
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51474571498
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51490286992
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=51490456739
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51489780221
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51490567577
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51490062037
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51490492292
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=51490262185
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51490520428
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51490492856
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51489308522
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51490577827
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-engine.yml` owner=unassigned latest=IN_PROGRESS run=51490245497
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=51490497740
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=51489971038

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:36:34Z `ci-tests.yml` run 51474571498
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
