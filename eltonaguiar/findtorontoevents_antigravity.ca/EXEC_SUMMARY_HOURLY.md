# Executive summary - full workflow coverage (2026-12-28T12:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 38
- scheduled `2hour_challenge.yml` PENDING run 52293343967 IN_PROGRESS
- scheduled `alpha-engine-fast.yml` PENDING run 52293230741 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 52293767282 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52293805916 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 52293123996 IN_PROGRESS
- scheduled `continuous-improvement-monitor.yml` PENDING run 52293745222 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52293703340 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 52293351969 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 52225732887 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52293198545 IN_PROGRESS
- scheduled `dynamic-universe.yml` PENDING run 52293871371 QUEUED
- scheduled `gainer-predictor.yml` PENDING run 52293014240 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52293189192 IN_PROGRESS
- scheduled `gha-quality-framework.yml` PENDING run 52293873576 IN_PROGRESS
- scheduled `gha-skipped-run-gate.yml` CANCELLED run 52275355445 CANCELLED
- scheduled `incubator-strategies.yml` PENDING run 52293757289 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52293408530 IN_PROGRESS
- scheduled `live_trading_canada.yml` PENDING run 52293850338 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52293898402 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52293514902 IN_PROGRESS
- scheduled `ml-feedback-retrain.yml` PENDING run 52293898509 IN_PROGRESS
- scheduled `momentum-catcher.yml` PENDING run 52293824401 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `penny-stock-picks.yml` PENDING run 52293693775 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 52293905178 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52293347041 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `signal-engine.yml` PENDING run 52293551055 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52293947965 IN_PROGRESS
- scheduled `signal_tracking.yml` CANCELLED run 52277482810 CANCELLED
- scheduled `skyrocket-detector.yml` PENDING run 52293230500 IN_PROGRESS
- scheduled `smart-money-tracker.yml` RED run 52284540378 FAILURE
- scheduled `smart-picks-tracker.yml` PENDING run 52293767899 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- scheduled `strategy-exploration.yml` PENDING run 52293880261 IN_PROGRESS
- scheduled `torontoevent-spike-scanner.yml` PENDING run 52291805720 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 393 |
| RED | 7 |
| PENDING | 30 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **415 of 459** (green, or non-green with an established cause). Still needing a log read: **44**.

## Changes since the previous check

- new RED: 1 - smart-money-tracker.yml
- turned GREEN: 5 - alpha-engine-live.yml, copy-trader-intelligence.yml, hindsight-learner.yml, outcome-resolver.yml, signal-integrator.yml
- newly pending: 29

## Active scheduled workflows needing attention: 36 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `smart-money-tracker.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `2hour_challenge.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| PENDING | `incubator-strategies.yml` | NEEDS_LOG | - |
| PENDING | `live_trading_canada.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `ml-feedback-retrain.yml` | NEEDS_LOG | - |
| PENDING | `momentum-catcher.yml` | NEEDS_LOG | - |
| PENDING | `penny-stock-picks.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |
| CANCELLED | `gha-skipped-run-gate.yml` | NEEDS_LOG | - |
| CANCELLED | `signal_tracking.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=52293343967
- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52293230741
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52293767282
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52293805916
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52293745222
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52293703340
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=52293351969
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52293198545
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `dynamic-universe.yml` owner=unassigned latest=QUEUED run=52293871371
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52293014240
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52293189192
- `gha-skipped-run-gate.yml` owner=unassigned latest=CANCELLED run=52275355445
- `incubator-strategies.yml` owner=unassigned latest=IN_PROGRESS run=52293757289
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52293408530
- `live_trading_canada.yml` owner=unassigned latest=IN_PROGRESS run=52293850338
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52293898402
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52293514902
- `ml-feedback-retrain.yml` owner=unassigned latest=IN_PROGRESS run=52293898509
- `momentum-catcher.yml` owner=unassigned latest=IN_PROGRESS run=52293824401
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-28T11:22:25Z `smart-money-tracker.yml` run 52284540378

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `smart-money-tracker.yml` run 52284540378 2026-12-28T11:22:25Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
