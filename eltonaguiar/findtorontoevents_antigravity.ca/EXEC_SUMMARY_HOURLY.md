# Executive summary - full workflow coverage (2026-12-29T01:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 18
- scheduled `alpha-engine-live.yml` PENDING run 52420233052 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52418507366 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52422306366 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52424352062 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52423600926 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52424243293 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52423484289 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52423331204 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52423961769 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `signal-engine.yml` PENDING run 52424252454 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 52423914211 IN_PROGRESS
- scheduled `smart-picks-tracker.yml` PENDING run 52424408718 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `strategy-exploration.yml` PENDING run 52418615953 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 412 |
| RED | 6 |
| PENDING | 14 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 459** (green, or non-green with an established cause). Still needing a log read: **29**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 0
- newly pending: 13

## Active scheduled workflows needing attention: 18 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52420233052
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52418507366
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52422306366
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52424352062
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=52424331819
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52423600926
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52424243293
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52423484289
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52423331204
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=52423961769
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `signal-engine.yml` owner=unassigned latest=IN_PROGRESS run=52424252454
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=52423914211
- `smart-picks-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52424408718
- `strategy-exploration.yml` owner=unassigned latest=IN_PROGRESS run=52418615953
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `statistical_validation.yml` run 52420269631 2026-12-29T00:51:18Z branch=main - class REAL_DATA_GUARD

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
