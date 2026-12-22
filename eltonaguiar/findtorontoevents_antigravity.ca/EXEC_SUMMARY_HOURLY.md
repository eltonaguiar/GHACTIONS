# Executive summary - full workflow coverage (2026-12-22T03:44Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: full.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 327; of those not green: 26
- scheduled `auto-shutdown-monitor.yml` RED run 50759094361 FAILURE
- scheduled `automated-reporting.yml` CANCELLED run 50772420241 CANCELLED
- scheduled `baby-strat-forward-paper.yml` PENDING run 50963492945 IN_PROGRESS
- scheduled `backfill.yml` RED run 50955805581 FAILURE
- scheduled `backtest-and-deploy.yml` RED run 50897358543 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 50591389955 FAILURE
- scheduled `copy-trader-forward-test.yml` PENDING run 50964740222 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 50965310703 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 50729403786 FAILURE
- scheduled `db-sync-to-mirror.yml` RED run 50748305919 FAILURE
- scheduled `fetch-movies-v3.yml` RED run 50766971098 FAILURE
- scheduled `forex-smart-picks.yml` RED run 50819517690 FAILURE
- scheduled `genome-daily-pipeline.yml` PENDING run 50961111334 IN_PROGRESS
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `gha-quality-framework.yml` RED run 50936063037 FAILURE
- scheduled `master-automation-scheduler.yml` PENDING run 50965832311 QUEUED
- scheduled `mysql-stale-picks-resolver.yml` RED run 50728714231 FAILURE
- scheduled `penny-stock-picks.yml` CANCELLED run 50799117762 CANCELLED
- scheduled `quant-auditor-deep-nightly.yml` RED run 50746417940 FAILURE
- scheduled `scrape-events.yml` RED run 50732438034 FAILURE
- scheduled `smart-money-tracker.yml` CANCELLED run 50789563491 CANCELLED
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `strategy-exploration.yml` RED run 50936082899 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `weekly_score_quartile_spread.yml` RED run 50826909615 FAILURE
- scheduled `worldclass-intelligence.yml` CANCELLED run 50790965331 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 391 |
| RED | 17 |
| PENDING | 9 |
| SKIPPED | 2 |
| CANCELLED | 8 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **422 of 443** (green, or non-green with an established cause). Still needing a log read: **21**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 5 - alpha-engine-live.yml, copy-trader-intelligence.yml, gainer-predictor.yml, hindsight-learner.yml, test-portfolios.yml
- newly pending: 8

## Active scheduled workflows needing attention: 26 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `backtest-and-deploy.yml` | WS_CLASS | 43384 |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `fetch-movies-v3.yml` | WS_CLASS | 43384 |
| RED | `forex-smart-picks.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `mysql-stale-picks-resolver.yml` | OWNER_DECISION | user |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `weekly_score_quartile_spread.yml` | GUARD_OK | none |
| PENDING | `baby-strat-forward-paper.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-forward-test.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| CANCELLED | `automated-reporting.yml` | NEEDS_LOG | - |
| CANCELLED | `penny-stock-picks.yml` | NEEDS_LOG | - |
| CANCELLED | `smart-money-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `worldclass-intelligence.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `automated-reporting.yml` owner=unassigned latest=CANCELLED run=50772420241
- `baby-strat-forward-paper.yml` owner=unassigned latest=IN_PROGRESS run=50963492945
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=50964388666
- `copy-trader-forward-test.yml` owner=unassigned latest=IN_PROGRESS run=50964740222
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=50965310703
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50780979849
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=50961111334
- `master-automation-scheduler.yml` owner=unassigned latest=QUEUED run=50965832311
- `penny-stock-picks.yml` owner=unassigned latest=CANCELLED run=50799117762
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `schedule-guard-gate.yml` owner=unassigned latest=QUEUED run=50965900655
- `smart-money-tracker.yml` owner=unassigned latest=CANCELLED run=50789563491
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=50936082899
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `workflow-lint.yml` owner=unassigned latest=IN_PROGRESS run=50965900735
- `workflow-pythonpath-guard.yml` owner=unassigned latest=IN_PROGRESS run=50965900617
- `worldclass-intelligence.yml` owner=unassigned latest=CANCELLED run=50790965331

## Workflow class with an unresolved mechanism (needs runner access)

- 4 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, fetch-movies-v3.yml, forex-smart-picks.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T02:38:24Z `backfill.yml` run 50955805581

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
