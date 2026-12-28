# Executive summary - full workflow coverage (2026-12-28T13:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 16
- scheduled `2hour_challenge.yml` PENDING run 52293343967 IN_PROGRESS
- scheduled `academic-strategies-daily.yml` PENDING run 52303168723 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52299633666 IN_PROGRESS
- scheduled `feed-health.yml` CANCELLED run 52297136357 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 52302278207 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52303277663 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 52303674719 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52303257948 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52301877442 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52303308076 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `smart-money-tracker.yml` RED run 52284540378 FAILURE
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 415 |
| RED | 7 |
| PENDING | 9 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **433 of 459** (green, or non-green with an established cause). Still needing a log read: **26**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 30 - alpha-engine-fast.yml, alpha-gainer-capture.yml, audit-dashboard.yml, claude-gainer-tracker.yml, continuous-improvement-monitor.yml, crypto-intraday-sim.yml, data-pipeline-test.yml, db-backup-email.yml
- newly pending: 7

## Active scheduled workflows needing attention: 16 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `smart-money-tracker.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `2hour_challenge.yml` | NEEDS_LOG | - |
| PENDING | `academic-strategies-daily.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| CANCELLED | `feed-health.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=52293343967
- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `academic-strategies-daily.yml` owner=unassigned latest=IN_PROGRESS run=52303168723
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52299633666
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `feed-health.yml` owner=unassigned latest=CANCELLED run=52297136357
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52302278207
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52303277663
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52303674719
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52303257948
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52301877442
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52303308076
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `smart-money-tracker.yml` owner=unassigned latest=FAILURE run=52284540378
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
- 2026-12-28T11:22:25Z `smart-money-tracker.yml` run 52284540378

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
