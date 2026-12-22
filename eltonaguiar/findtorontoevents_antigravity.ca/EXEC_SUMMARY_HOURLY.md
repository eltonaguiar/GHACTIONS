# Executive summary - full workflow coverage (2026-12-22T11:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 327; of those not green: 16
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `clean-ledger-v2-rebuild.yml` RED run 50988153235 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51039776104 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` RED run 50996454096 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51042371211 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 51019478942 CANCELLED
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `penny-stock-picks.yml` CANCELLED run 50799117762 CANCELLED
- scheduled `quant-auditor-deep-nightly.yml` RED run 50993278174 FAILURE
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `smart-money-tracker.yml` CANCELLED run 50789563491 CANCELLED
- scheduled `sports-clv-closing-capture.yml` PENDING run 51044677447 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `strategy-exploration.yml` RED run 50936082899 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `worldclass-intelligence.yml` CANCELLED run 50790965331 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 403 |
| RED | 11 |
| PENDING | 3 |
| SKIPPED | 2 |
| CANCELLED | 8 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **429 of 443** (green, or non-green with an established cause). Still needing a log read: **14**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 7 - alpha-engine-fast.yml, audit-dashboard.yml, hindsight-learner.yml, live_spike_trading.yml, low-score-tracker.yml, signal-integrator.yml, test-portfolios.yml
- newly pending: 2

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `penny-stock-picks.yml` | NEEDS_LOG | - |
| CANCELLED | `smart-money-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `worldclass-intelligence.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51039776104
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51042371211
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=51019478942
- `penny-stock-picks.yml` owner=unassigned latest=CANCELLED run=50799117762
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `smart-money-tracker.yml` owner=unassigned latest=CANCELLED run=50789563491
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=50936082899
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `worldclass-intelligence.yml` owner=unassigned latest=CANCELLED run=50790965331

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T03:48:09Z `branch-large-file-dup-guard.yml` run 50966307680
- 2026-12-22T03:48:10Z `weekly_score_quartile_spread.yml` run 50966311159
- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T06:13:23Z `clean-ledger-v2-rebuild.yml` run 50988153235
- 2026-12-22T06:45:07Z `quant-auditor-deep-nightly.yml` run 50993278174
- 2026-12-22T07:04:45Z `db-sync-to-mirror.yml` run 50996454096
- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307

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
