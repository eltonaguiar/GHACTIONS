# Executive summary - full workflow coverage (2026-12-29T08:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 22
- scheduled `alpha-engine-fast.yml` PENDING run 52479994908 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 52480663666 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52480609979 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52480527341 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52480157104 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 52479912347 IN_PROGRESS
- scheduled `continuous-improvement-monitor.yml` PENDING run 52480491300 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52480331356 IN_PROGRESS
- scheduled `dynamic-universe.yml` PENDING run 52480583784 IN_PROGRESS
- scheduled `fred-macro-refresh.yml` RED run 52469362883 FAILURE
- scheduled `hindsight-learner.yml` PENDING run 52480716181 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52480173001 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52480618778 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52480590218 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `prediction-market-agents.yml` PENDING run 52480583427 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52480731937 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 52480711338 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52480616549 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 410 |
| RED | 7 |
| PENDING | 16 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **429 of 460** (green, or non-green with an established cause). Still needing a log read: **31**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 10 - ci-tests.yml, copy-trader-intelligence.yml, db-sync-tmp-reaper.yml, gainer-predictor.yml, gha-summary-report.yml, guard-bare-git-add.yml, qa-market-validation.yml, test-portfolios.yml
- newly pending: 14

## Active scheduled workflows needing attention: 21 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `fred-macro-refresh.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52479994908
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52480663666
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52480609979
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52480527341
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52480491300
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52480331356
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=52480583784
- `fred-macro-refresh.yml` owner=unassigned latest=FAILURE run=52469362883
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52480716181
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52480173001
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52480618778
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52480590218
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52480583427
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52480731937
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `self_optimizing_trading.yml` owner=unassigned latest=IN_PROGRESS run=52480711338
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52480616549

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631
- 2026-12-29T07:02:45Z `fred-macro-refresh.yml` run 52469362883
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408
- 2026-12-29T08:17:27Z `auto-shutdown-monitor.yml` run 52480157104

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `auto-shutdown-monitor.yml` run 52480157104 2026-12-29T08:17:27Z branch=main - class GUARD_OK

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
