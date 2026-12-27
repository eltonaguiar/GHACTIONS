# Executive summary - full workflow coverage (2026-12-27T07:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 335; of those not green: 14
- scheduled `alpha-engine-live.yml` PENDING run 52069441982 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52055669292 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `branch-large-file-dup-guard.yml` PENDING run 52069163562 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 52071841030 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 52057693852 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` PENDING run 52072644601 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52073348353 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52074456393 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` RED run 52032346754 FAILURE
- scheduled `update-creator-news.yml` RED run 52070175398 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 416 |
| RED | 7 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **436 of 458** (green, or non-green with an established cause). Still needing a log read: **22**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 23 - alpha-engine-fast.yml, claude-gainer-tracker.yml, continuous-improvement-monitor.yml, crypto-intraday-sim.yml, data-pipeline-test.yml, deploy-battleground-ftp.yml, deploy-riseoftheclaw.yml, genome-daily-pipeline.yml
- newly pending: 6

## Active scheduled workflows needing attention: 14 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `update-creator-news.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52069441982
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52055669292
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52071841030
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52073348353
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52074456393
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=52032346754
- `update-creator-news.yml` owner=unassigned latest=FAILURE run=52070175398
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-27T00:35:30Z `strategy-exploration.yml` run 52032346754
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750
- 2026-12-27T06:40:15Z `update-creator-news.yml` run 52070175398
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `update-creator-news.yml` run 52070175398 2026-12-27T06:40:15Z branch=main - class NEEDS_LOG
- `secret-rotation-check.yml` run 52073756975 2026-12-27T07:15:00Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
