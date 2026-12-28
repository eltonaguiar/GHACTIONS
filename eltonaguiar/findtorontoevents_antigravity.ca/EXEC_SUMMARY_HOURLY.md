# Executive summary - full workflow coverage (2026-12-28T18:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 331; of those not green: 18
- scheduled `alpha-engine-fast.yml` PENDING run 52355689849 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `check-streamer-status.yml` CANCELLED run 52341588468 CANCELLED
- scheduled `crypto-intraday-sim.yml` PENDING run 52356255171 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52355570809 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52355651702 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52356600980 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52356022898 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 52357023520 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52356093512 PENDING
- scheduled `ml-feedback-loop.yml` PENDING run 52356939662 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `prediction-market-agents.yml` PENDING run 52356547486 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52356592320 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `smart-picks-tracker.yml` PENDING run 52356312807 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 6 |
| PENDING | 12 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **431 of 459** (green, or non-green with an established cause). Still needing a log read: **28**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 5 - alpha-engine-live.yml, audit-dashboard.yml, copy-trader-intelligence.yml, signal-integrator.yml, sports-clv-closing-capture.yml
- newly pending: 11

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `ml-feedback-loop.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `check-streamer-status.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52355689849
- `check-streamer-status.yml` owner=unassigned latest=CANCELLED run=52341588468
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52356255171
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52355570809
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52355651702
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52356600980
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52356022898
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52357023520
- `meta-strategy.yml` owner=unassigned latest=PENDING run=52356093512
- `ml-feedback-loop.yml` owner=unassigned latest=IN_PROGRESS run=52356939662
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52356547486
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52356592320
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `smart-picks-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52356312807
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448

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
