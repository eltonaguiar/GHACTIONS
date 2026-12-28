# Executive summary - full workflow coverage (2026-12-28T16:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 16
- scheduled `alpha-engine-fast.yml` PENDING run 52334268960 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 52334980402 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52334835515 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `ci-tests.yml` PENDING run 52335664966 QUEUED
- scheduled `continuous-improvement-monitor.yml` PENDING run 52334778488 IN_PROGRESS
- scheduled `db-sync-tmp-reaper.yml` PENDING run 52335619335 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52334236561 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52334063486 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52335091440 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52334350113 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- scheduled `test-portfolios.yml` PENDING run 52335772891 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 415 |
| RED | 6 |
| PENDING | 11 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **433 of 459** (green, or non-green with an established cause). Still needing a log read: **26**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 6 - alpha-engine-live.yml, copy-trader-intelligence.yml, genome-daily-pipeline.yml, quan-engine-live.yml, signal-integrator.yml, smart-money-tracker.yml
- newly pending: 9

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52334268960
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52334980402
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52334835515
- `ci-tests.yml` owner=unassigned latest=QUEUED run=52335664966
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52334778488
- `db-sync-tmp-reaper.yml` owner=unassigned latest=IN_PROGRESS run=52335619335
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52334236561
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52334063486
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52335091440
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52334350113
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52335772891
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None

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
