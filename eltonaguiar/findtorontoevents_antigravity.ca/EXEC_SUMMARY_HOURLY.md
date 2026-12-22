# Executive summary - full workflow coverage (2026-12-22T07:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 325; of those not green: 22
- scheduled `alpha-engine-live.yml` PENDING run 50991508131 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 50759094361 FAILURE
- scheduled `automated-reporting.yml` CANCELLED run 50772420241 CANCELLED
- scheduled `clean-ledger-v2-rebuild.yml` RED run 50988153235 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 50995158473 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` RED run 50996454096 FAILURE
- scheduled `fetch-movies-v3.yml` RED run 50766971098 FAILURE
- scheduled `forex-smart-picks.yml` RED run 50819517690 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 50997685840 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 50989318653 CANCELLED
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `mirror-site.yml` RED run 50991529149 FAILURE
- scheduled `penny-stock-picks.yml` CANCELLED run 50799117762 CANCELLED
- scheduled `quant-auditor-deep-nightly.yml` RED run 50993278174 FAILURE
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `signal-integrator.yml` PENDING run 50999350463 IN_PROGRESS
- scheduled `smart-money-tracker.yml` CANCELLED run 50789563491 CANCELLED
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `strategy-exploration.yml` RED run 50936082899 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 50999255387 IN_PROGRESS
- scheduled `worldclass-intelligence.yml` CANCELLED run 50790965331 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 397 |
| RED | 14 |
| PENDING | 5 |
| SKIPPED | 2 |
| CANCELLED | 9 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **424 of 443** (green, or non-green with an established cause). Still needing a log read: **19**.

## Changes since the previous check

- new RED: 1 - mirror-site.yml
- turned GREEN: 15 - alpha-engine-fast.yml, backtest-and-deploy.yml, cross-db-audit.yml, deploy-riseoftheclaw.yml, gha-quality-framework.yml, hub-sync.yml, live_spike_trading.yml, meme-scanner.yml
- newly pending: 4

## Active scheduled workflows needing attention: 22 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `fetch-movies-v3.yml` | WS_CLASS | 43384 |
| RED | `forex-smart-picks.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `mirror-site.yml` | NEEDS_LOG | - |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `automated-reporting.yml` | NEEDS_LOG | - |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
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
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=50991508131
- `automated-reporting.yml` owner=unassigned latest=CANCELLED run=50772420241
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=50995158473
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=50997685840
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=50989318653
- `mirror-site.yml` owner=unassigned latest=FAILURE run=50991529149
- `penny-stock-picks.yml` owner=unassigned latest=CANCELLED run=50799117762
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=50999350463
- `smart-money-tracker.yml` owner=unassigned latest=CANCELLED run=50789563491
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=50936082899
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=50999255387
- `worldclass-intelligence.yml` owner=unassigned latest=CANCELLED run=50790965331

## Workflow class with an unresolved mechanism (needs runner access)

- 4 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml, fetch-movies-v3.yml, forex-smart-picks.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T03:48:09Z `branch-large-file-dup-guard.yml` run 50966307680
- 2026-12-22T03:48:10Z `weekly_score_quartile_spread.yml` run 50966311159
- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T06:13:23Z `clean-ledger-v2-rebuild.yml` run 50988153235
- 2026-12-22T06:34:24Z `mirror-site.yml` run 50991529149
- 2026-12-22T06:45:07Z `quant-auditor-deep-nightly.yml` run 50993278174
- 2026-12-22T07:04:45Z `db-sync-to-mirror.yml` run 50996454096

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `workflow-lint.yml` run 50989634219 2026-12-22T06:22:36Z branch=main - class NEEDS_LOG
- `mirror-site.yml` run 50991529149 2026-12-22T06:34:24Z branch=main - class NEEDS_LOG
- `quant-auditor-deep-nightly.yml` run 50993278174 2026-12-22T06:45:07Z branch=main - class FIXED_MERGED
- `workflow-lint.yml` run 50993436637 2026-12-22T06:46:03Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 50996454096 2026-12-22T07:04:45Z branch=main - class WS_CLASS

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
