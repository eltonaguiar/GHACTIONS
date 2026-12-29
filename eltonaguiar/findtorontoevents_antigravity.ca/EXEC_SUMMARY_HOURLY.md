# Executive summary - full workflow coverage (2026-12-29T05:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 334; of those not green: 19
- scheduled `alpha-engine-live.yml` PENDING run 52450059746 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52448777655 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52452769028 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 52451605728 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52455685995 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52455301963 IN_PROGRESS
- scheduled `hub-sync.yml` PENDING run 52455691951 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 52455706769 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52454975362 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52454717981 IN_PROGRESS
- scheduled `quick-guess-ml.yml` PENDING run 52455721582 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52455714827 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `skyrocket-detector.yml` PENDING run 52455689041 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` PENDING run 52455830754 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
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

End-to-end reviewed: **432 of 459** (green, or non-green with an established cause). Still needing a log read: **27**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 2 - mysql-trading-sync.yml, pick-monitor-30min.yml
- newly pending: 12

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
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quick-guess-ml.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52450059746
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52448777655
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52452769028
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52455685995
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52455301963
- `hub-sync.yml` owner=unassigned latest=IN_PROGRESS run=52455691951
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52455706769
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52454975362
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52454717981
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `quick-guess-ml.yml` owner=unassigned latest=IN_PROGRESS run=52455721582
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=52455714827
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=52455689041
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631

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
