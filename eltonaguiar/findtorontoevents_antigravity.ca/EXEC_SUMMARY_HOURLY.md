# Executive summary - full workflow coverage (2026-12-27T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 21
- scheduled `alpha-engine-fast.yml` PENDING run 52043250827 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52043610097 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 52043437195 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52043140430 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52043629968 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52043311886 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52043595682 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52043607390 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `prediction-market-agents.yml` PENDING run 52043596706 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52043633301 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-engine.yml` PENDING run 52043415792 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52043603470 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` RED run 52032346754 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` PENDING run 52042340630 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 408 |
| RED | 8 |
| PENDING | 14 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **427 of 458** (green, or non-green with an established cause). Still needing a log read: **31**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 7 - alpha-engine-live.yml, audit-dashboard.yml, copy-trader-intelligence.yml, dynamic-alpha-engine.yml, gha-log-archive.yml, signal-integrator.yml, torontoevent-rapid-validation.yml
- newly pending: 12

## Active scheduled workflows needing attention: 19 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-refresh.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52043250827
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52043610097
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=52042935317
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52043437195
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52043140430
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52043629968
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52043311886
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52043595682
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52043607390
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `picks-now-refresh.yml` owner=unassigned latest=FAILURE run=51990274676
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52043596706
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52043633301
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51914259278
- `signal-engine.yml` owner=unassigned latest=IN_PROGRESS run=52043415792
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52043603470
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=52032346754
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T18:31:22Z `picks-now-refresh.yml` run 51990274676
- 2026-12-27T00:35:30Z `strategy-exploration.yml` run 52032346754
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750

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
