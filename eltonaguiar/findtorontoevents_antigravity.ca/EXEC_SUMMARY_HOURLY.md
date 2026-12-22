# Executive summary - full workflow coverage (2026-12-22T12:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 326; of those not green: 37
- scheduled `2hour_challenge.yml` PENDING run 51055277195 IN_PROGRESS
- scheduled `alpha-engine-fast.yml` PENDING run 51055223239 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 51055746990 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51055977381 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51055888773 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51055780092 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51053984435 FAILURE
- scheduled `continuous-improvement-monitor.yml` PENDING run 51055654265 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 51055607943 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 51055297976 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` RED run 50996454096 FAILURE
- scheduled `dynamic-universe.yml` PENDING run 51055851763 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51054974428 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51055081600 IN_PROGRESS
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `hindsight-learner.yml` PENDING run 51056088092 IN_PROGRESS
- scheduled `hoffman-tracker.yml` PENDING run 51056085901 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51055348069 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51055827122 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51055555759 PENDING
- scheduled `ml-feedback-retrain.yml` PENDING run 51055836023 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 51056074721 IN_PROGRESS
- scheduled `penny-stock-picks.yml` PENDING run 51055589123 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51054587855 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51055839776 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51054308156 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51056102023 IN_PROGRESS
- scheduled `quant-auditor-deep-nightly.yml` RED run 50993278174 FAILURE
- scheduled `realtime-challenge.yml` PENDING run 51056092419 IN_PROGRESS
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 51056083954 IN_PROGRESS
- scheduled `signal-engine.yml` PENDING run 51055531953 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 51055964608 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `strategy-exploration.yml` PENDING run 51055838348 IN_PROGRESS
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 382 |
| RED | 10 |
| PENDING | 29 |
| SKIPPED | 2 |
| CANCELLED | 4 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **407 of 443** (green, or non-green with an established cause). Still needing a log read: **36**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 4 - copy-trader-intelligence.yml, smart-money-tracker.yml, sports-clv-closing-capture.yml, worldclass-intelligence.yml
- newly pending: 26

## Active scheduled workflows needing attention: 36 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `2hour_challenge.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `hoffman-tracker.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `ml-feedback-retrain.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `penny-stock-picks.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `realtime-challenge.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=51055277195
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51055223239
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=51055746990
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51055977381
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51055888773
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51055780092
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=51055654265
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51055607943
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=51055297976
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=51055851763
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51054974428
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51055081600
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51056088092
- `hoffman-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51056085901
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51055348069
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51055827122
- `meta-strategy.yml` owner=unassigned latest=PENDING run=51055555759
- `ml-feedback-retrain.yml` owner=unassigned latest=IN_PROGRESS run=51055836023
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51056074721
- `penny-stock-picks.yml` owner=unassigned latest=IN_PROGRESS run=51055589123
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=51054587855

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T03:48:09Z `branch-large-file-dup-guard.yml` run 50966307680
- 2026-12-22T03:48:10Z `weekly_score_quartile_spread.yml` run 50966311159
- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T06:45:07Z `quant-auditor-deep-nightly.yml` run 50993278174
- 2026-12-22T07:04:45Z `db-sync-to-mirror.yml` run 50996454096
- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-22T12:10:39Z `clean-ledger-v2-rebuild.yml` run 51053984435

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `clean-ledger-v2-rebuild.yml` run 51053984435 2026-12-22T12:10:39Z branch=main - class WS_CLASS

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
