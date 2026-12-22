# Executive summary - full workflow coverage (2026-12-22T08:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 326; of those not green: 29
- scheduled `alpha-engine-fast.yml` PENDING run 51008595785 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51009363721 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51009272464 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51009115084 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `automated-reporting.yml` CANCELLED run 50772420241 CANCELLED
- scheduled `clean-ledger-v2-rebuild.yml` RED run 50988153235 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 51009040731 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` RED run 50996454096 FAILURE
- scheduled `fetch-movies-v3.yml` RED run 50766971098 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51008362038 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 50989318653 CANCELLED
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `hindsight-learner.yml` PENDING run 51009447953 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51008782901 IN_PROGRESS
- scheduled `market_beating.yml` RED run 50850436512 FAILURE
- scheduled `multi-asset-scanner.yml` PENDING run 51009461584 IN_PROGRESS
- scheduled `penny-stock-picks.yml` CANCELLED run 50799117762 CANCELLED
- scheduled `prediction-market-agents.yml` PENDING run 51009243239 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51007797544 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51009467492 IN_PROGRESS
- scheduled `quant-auditor-deep-nightly.yml` RED run 50993278174 FAILURE
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 51009479050 IN_PROGRESS
- scheduled `smart-money-tracker.yml` CANCELLED run 50789563491 CANCELLED
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `strategy-exploration.yml` RED run 50936082899 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `worldclass-intelligence.yml` CANCELLED run 50790965331 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 389 |
| RED | 13 |
| PENDING | 14 |
| SKIPPED | 2 |
| CANCELLED | 9 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **415 of 443** (green, or non-green with an established cause). Still needing a log read: **28**.

## Changes since the previous check

- new RED: 1 - market_beating.yml
- turned GREEN: 6 - alpha-engine-live.yml, copy-trader-intelligence.yml, forex-smart-picks.yml, mirror-site.yml, signal-integrator.yml, test-portfolios.yml
- newly pending: 13

## Active scheduled workflows needing attention: 28 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `fetch-movies-v3.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `market_beating.yml` | NEEDS_LOG | - |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| CANCELLED | `automated-reporting.yml` | NEEDS_LOG | - |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `penny-stock-picks.yml` | NEEDS_LOG | - |
| CANCELLED | `smart-money-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `worldclass-intelligence.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51008595785
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51009363721
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51009272464
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51009115084
- `automated-reporting.yml` owner=unassigned latest=CANCELLED run=50772420241
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51009040731
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=51009527694
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51008362038
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=50989318653
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51009447953
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51008782901
- `market_beating.yml` owner=unassigned latest=FAILURE run=50850436512
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51009461584
- `penny-stock-picks.yml` owner=unassigned latest=CANCELLED run=50799117762
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51009243239
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51007797544
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51009467492
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `self_optimizing_trading.yml` owner=unassigned latest=IN_PROGRESS run=51009479050
- `smart-money-tracker.yml` owner=unassigned latest=CANCELLED run=50789563491

## Workflow class with an unresolved mechanism (needs runner access)

- 3 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml, fetch-movies-v3.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T03:48:09Z `branch-large-file-dup-guard.yml` run 50966307680
- 2026-12-22T03:48:10Z `weekly_score_quartile_spread.yml` run 50966311159
- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T06:13:23Z `clean-ledger-v2-rebuild.yml` run 50988153235
- 2026-12-22T06:45:07Z `quant-auditor-deep-nightly.yml` run 50993278174
- 2026-12-22T07:04:45Z `db-sync-to-mirror.yml` run 50996454096
- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `auto-shutdown-monitor.yml` run 51008803307 2026-12-22T08:17:04Z branch=main - class GUARD_OK

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
