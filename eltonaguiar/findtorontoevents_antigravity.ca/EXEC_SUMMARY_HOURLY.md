# Executive summary - full workflow coverage (2026-12-29T07:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 17
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52468560654 IN_PROGRESS
- scheduled `db-sync-tmp-reaper.yml` PENDING run 52472096785 IN_PROGRESS
- scheduled `fred-macro-refresh.yml` RED run 52469362883 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52470723664 IN_PROGRESS
- scheduled `gha-summary-report.yml` PENDING run 52467883864 IN_PROGRESS
- scheduled `guard-bare-git-add.yml` PENDING run 52472061225 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52471630847 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52470342243 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52471634950 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `test-portfolios.yml` PENDING run 52472173657 IN_PROGRESS
- scheduled `torontoevent-rapid-validation.yml` RED run 52468954071 FAILURE
- scheduled `torontoevent-spike-scanner.yml` RED run 52469934422 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 9 |
| PENDING | 10 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **434 of 459** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 3 - fred-macro-refresh.yml, torontoevent-rapid-validation.yml, torontoevent-spike-scanner.yml
- turned GREEN: 20 - alpha-engine-fast.yml, backtest-and-deploy.yml, cross-db-audit.yml, daily-feed-summary.yml, data-pipeline-test.yml, db-backup-email.yml, deploy-riseoftheclaw.yml, dna_strategy_pipeline.yml
- newly pending: 7

## Active scheduled workflows needing attention: 16 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `fred-macro-refresh.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-summary-report.yml` | FIXED_PR | 43384 |
| PENDING | `guard-bare-git-add.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- `gha-summary-report.yml` PR #2557 - latest main run IN_PROGRESS (2026-12-29T06:52:02Z)

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=52470740769
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52468560654
- `db-sync-tmp-reaper.yml` owner=unassigned latest=IN_PROGRESS run=52472096785
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `fred-macro-refresh.yml` owner=unassigned latest=FAILURE run=52469362883
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52470723664
- `guard-bare-git-add.yml` owner=unassigned latest=IN_PROGRESS run=52472061225
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52471630847
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52470342243
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52471634950
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52472173657
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631
- 2026-12-29T07:00:01Z `torontoevent-rapid-validation.yml` run 52468954071
- 2026-12-29T07:02:45Z `fred-macro-refresh.yml` run 52469362883
- 2026-12-29T07:06:43Z `torontoevent-spike-scanner.yml` run 52469934422
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `deploy-fc-api-hotfix.yml` run 52464931172 2026-12-29T06:30:43Z branch=main - class NEEDS_LOG
- `db-password-leak-guard.yml` run 52468112013 2026-12-29T06:53:40Z branch=fix/closed-picks-retention-20261229 - class BY_DESIGN_IDLE
- `db-password-leak-guard.yml` run 52468146610 2026-12-29T06:53:56Z branch=feat/monitor-blocked-verdict - class BY_DESIGN_IDLE
- `torontoevent-rapid-validation.yml` run 52468954071 2026-12-29T07:00:01Z branch=main - class WS_CLASS
- `fred-macro-refresh.yml` run 52469362883 2026-12-29T07:02:45Z branch=main - class NEEDS_LOG
- `secret-rotation-check.yml` run 52471585408 2026-12-29T07:18:13Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- `gha-summary-report.yml` blob ABSENT on main

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
