# Executive summary - full workflow coverage (2026-12-22T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 324; of those not green: 32
- scheduled `alpha-engine-fast.yml` PENDING run 50989376014 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 50759094361 FAILURE
- scheduled `automated-reporting.yml` CANCELLED run 50772420241 CANCELLED
- scheduled `backtest-and-deploy.yml` RED run 50897358543 FAILURE
- scheduled `clean-ledger-v2-rebuild.yml` RED run 50988153235 FAILURE
- scheduled `cross-db-audit.yml` PENDING run 50989393958 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` RED run 50748305919 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 50989337550 IN_PROGRESS
- scheduled `fetch-movies-v3.yml` RED run 50766971098 FAILURE
- scheduled `forex-smart-picks.yml` RED run 50819517690 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 50989126475 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 50989318653 IN_PROGRESS
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `gha-quality-framework.yml` RED run 50936063037 FAILURE
- scheduled `hub-sync.yml` PENDING run 50989358300 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 50989434212 IN_PROGRESS
- scheduled `meme-scanner.yml` PENDING run 50989327413 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 50985681103 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 50989338661 IN_PROGRESS
- scheduled `penny-stock-picks.yml` CANCELLED run 50799117762 CANCELLED
- scheduled `polymarket-signals.yml` PENDING run 50988801598 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 50988451176 IN_PROGRESS
- scheduled `quant-auditor-deep-nightly.yml` RED run 50746417940 FAILURE
- scheduled `quick-guess-ml.yml` PENDING run 50989338702 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 50989418344 IN_PROGRESS
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `skyrocket-detector.yml` PENDING run 50989377541 IN_PROGRESS
- scheduled `smart-money-tracker.yml` CANCELLED run 50789563491 CANCELLED
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `strategy-exploration.yml` RED run 50936082899 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `worldclass-intelligence.yml` CANCELLED run 50790965331 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 387 |
| RED | 15 |
| PENDING | 15 |
| SKIPPED | 2 |
| CANCELLED | 8 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **416 of 443** (green, or non-green with an established cause). Still needing a log read: **27**.

## Changes since the previous check

- new RED: 1 - clean-ledger-v2-rebuild.yml
- turned GREEN: 6 - alpha-engine-live.yml, claude-gainer-ml-live.yml, claude-gainer-tracker.yml, copy-trader-intelligence.yml, gha-stale-workflows-audit.yml, test-portfolios.yml
- newly pending: 13

## Active scheduled workflows needing attention: 31 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backtest-and-deploy.yml` | WS_CLASS | 43384 |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `fetch-movies-v3.yml` | WS_CLASS | 43384 |
| RED | `forex-smart-picks.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `cross-db-audit.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `meme-scanner.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quick-guess-ml.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| CANCELLED | `automated-reporting.yml` | NEEDS_LOG | - |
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
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=50989376014
- `automated-reporting.yml` owner=unassigned latest=CANCELLED run=50772420241
- `cross-db-audit.yml` owner=unassigned latest=IN_PROGRESS run=50989393958
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=50989337550
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=50989126475
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=50989318653
- `hub-sync.yml` owner=unassigned latest=IN_PROGRESS run=50989358300
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=50989434212
- `meme-scanner.yml` owner=unassigned latest=IN_PROGRESS run=50989327413
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=50985681103
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=50989338661
- `penny-stock-picks.yml` owner=unassigned latest=CANCELLED run=50799117762
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=50988801598
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=50988451176
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `quick-guess-ml.yml` owner=unassigned latest=IN_PROGRESS run=50989338702
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=50989418344
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=50989377541
- `smart-money-tracker.yml` owner=unassigned latest=CANCELLED run=50789563491
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=50936082899

## Workflow class with an unresolved mechanism (needs runner access)

- 5 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml, fetch-movies-v3.yml, forex-smart-picks.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T03:48:09Z `branch-large-file-dup-guard.yml` run 50966307680
- 2026-12-22T03:48:10Z `weekly_score_quartile_spread.yml` run 50966311159
- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T06:13:23Z `clean-ledger-v2-rebuild.yml` run 50988153235

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `gha-log-archive.yml` run 50980494991 2026-12-22T05:23:25Z branch=main - class RESTORED
- `clean-ledger-v2-rebuild.yml` run 50988153235 2026-12-22T06:13:23Z branch=main - class WS_CLASS

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
