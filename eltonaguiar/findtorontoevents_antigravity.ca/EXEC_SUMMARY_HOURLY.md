# Executive summary - full workflow coverage (2026-12-30T05:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 13
- scheduled `ab_analysis.yml` PENDING run 52685963359 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52682833854 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 52680296062 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52684827611 IN_PROGRESS
- scheduled `holdout-power-refresh.yml` PENDING run 52685975504 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52684462346 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52686119706 IN_PROGRESS
- scheduled `smart-picks-tracker.yml` PENDING run 52685226409 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52648023229 FAILURE
- scheduled `test-portfolios.yml` PENDING run 52686005002 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 419 |
| RED | 6 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **437 of 460** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 1 - db-backup-email.yml
- turned GREEN: 7 - analyst-tracker.yml, audit-dashboard.yml, gha-queue-audit.yml, hindsight-learner.yml, live_spike_trading.yml, low-score-tracker.yml, multi-asset-scanner.yml
- newly pending: 7

## Active scheduled workflows needing attention: 13 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `ab_analysis.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `holdout-power-refresh.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ab_analysis.yml` owner=unassigned latest=IN_PROGRESS run=52685963359
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52682833854
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52684827611
- `holdout-power-refresh.yml` owner=unassigned latest=IN_PROGRESS run=52685975504
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52684462346
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52686119706
- `smart-picks-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52685226409
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52686005002
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408
- 2026-12-30T00:41:56Z `statistical_validation.yml` run 52648023229
- 2026-12-30T04:37:01Z `db-backup-email.yml` run 52680296062

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-backup-email.yml` run 52680296062 2026-12-30T04:37:01Z branch=main - class NEEDS_SECRET

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
