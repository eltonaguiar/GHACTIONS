# Executive summary - full workflow coverage (2026-12-26T17:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 44
- scheduled `alpha-engine-live.yml` PENDING run 51975097767 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51981150591 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51973729643 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `backfill.yml` RED run 51976467686 FAILURE
- scheduled `check-streamer-status.yml` RED run 51978490565 FAILURE
- scheduled `claude-gainer-tracker.yml` RED run 51973250090 FAILURE
- scheduled `claudes-test-portfolios.yml` RED run 51981750454 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51978814754 IN_PROGRESS
- scheduled `cross-aggregator.yml` PENDING run 51979610156 IN_PROGRESS
- scheduled `crypto-ohlcv-refresh.yml` RED run 51978662851 FAILURE
- scheduled `daily-feed-summary.yml` RED run 51973218225 FAILURE
- scheduled `daily-top-picks-filter.yml` RED run 51974756020 FAILURE
- scheduled `dashboard-pick-trader.yml` RED run 51976917050 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` RED run 51981016833 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51979902749 FAILURE
- scheduled `deploy-riseoftheclaw.yml` RED run 51980378024 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51980277710 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` RED run 51966011595 FAILURE
- scheduled `gha-log-archive.yml` PENDING run 51981777632 IN_PROGRESS
- scheduled `ghcopilot-paper-monitor.yml` RED run 51974900075 FAILURE
- scheduled `live-monitor-refresh.yml` RED run 51977491247 FAILURE
- scheduled `low-score-tracker.yml` RED run 51981524752 FAILURE
- scheduled `mega-mutation-tracker.yml` RED run 51976596982 FAILURE
- scheduled `meme-scanner-v2.yml` RED run 51980594781 FAILURE
- scheduled `mysql-trading-sync.yml` RED run 51978981084 FAILURE
- scheduled `outcome-resolver.yml` RED run 51977712847 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-live-pnl.yml` RED run 51974774242 FAILURE
- scheduled `quan-engine-live.yml` RED run 51981262574 FAILURE
- scheduled `rapid-validation-CLAUDECODE_Feb152026.yml` RED run 51974784655 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `sidecar-status-update.yml` RED run 51973376286 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51981764365 IN_PROGRESS
- scheduled `spike-scanner.yml` RED run 51975285128 FAILURE
- scheduled `sports-clv-closing-capture.yml` PENDING run 51981569021 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `strategy-funnel-hourly.yml` RED run 51975856359 FAILURE
- scheduled `strategy-hub-db-publish.yml` RED run 51975267651 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51981883874 IN_PROGRESS
- scheduled `what-worked-insights.yml` RED run 51978207411 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 377 |
| RED | 36 |
| PENDING | 17 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **402 of 458** (green, or non-green with an established cause). Still needing a log read: **56**.

## Changes since the previous check

- new RED: 7 - audit-dashboard.yml, claudes-test-portfolios.yml, crypto-ohlcv-refresh.yml, daily-top-picks-filter.yml, rapid-validation-CLAUDECODE_Feb152026.yml, spike-scanner.yml, what-worked-insights.yml
- turned GREEN: 8 - alpha-engine-fast.yml, analyst-tracker.yml, ci-tests.yml, ema-retracement-scan.yml, feed-health.yml, live_spike_trading.yml, qa-market-validation.yml, torontoevent-spike-scanner.yml
- newly pending: 11

## Active scheduled workflows needing attention: 42 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `claude-gainer-tracker.yml` | FIXED | 43384 |
| RED | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| RED | `crypto-ohlcv-refresh.yml` | NEEDS_LOG | - |
| RED | `daily-feed-summary.yml` | NEEDS_LOG | - |
| RED | `daily-top-picks-filter.yml` | NEEDS_LOG | - |
| RED | `dashboard-pick-trader.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| RED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| RED | `ghcopilot-paper-monitor.yml` | NEEDS_LOG | - |
| RED | `live-monitor-refresh.yml` | NEEDS_LOG | - |
| RED | `low-score-tracker.yml` | NEEDS_LOG | - |
| RED | `mega-mutation-tracker.yml` | NEEDS_LOG | - |
| RED | `meme-scanner-v2.yml` | NEEDS_LOG | - |
| RED | `mysql-trading-sync.yml` | NEEDS_LOG | - |
| RED | `outcome-resolver.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| RED | `quan-engine-live.yml` | NEEDS_LOG | - |
| RED | `rapid-validation-CLAUDECODE_Feb152026.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `sidecar-status-update.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `strategy-funnel-hourly.yml` | NEEDS_LOG | - |
| RED | `strategy-hub-db-publish.yml` | NEEDS_LOG | - |
| RED | `what-worked-insights.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `cross-aggregator.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `spike-scanner.yml`, `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51975097767
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51981150591
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51973729643
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51978490565
- `claudes-test-portfolios.yml` owner=unassigned latest=FAILURE run=51981750454
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51978814754
- `cross-aggregator.yml` owner=unassigned latest=IN_PROGRESS run=51979610156
- `crypto-ohlcv-refresh.yml` owner=unassigned latest=FAILURE run=51978662851
- `daily-feed-summary.yml` owner=unassigned latest=FAILURE run=51973218225
- `daily-top-picks-filter.yml` owner=unassigned latest=FAILURE run=51974756020
- `dashboard-pick-trader.yml` owner=unassigned latest=FAILURE run=51976917050
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=51981016833
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51979902749
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51980822951
- `deploy-riseoftheclaw.yml` owner=unassigned latest=FAILURE run=51980378024
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `f821-gate.yml` owner=unassigned latest=QUEUED run=51981807473
- `fix-survival.yml` owner=unassigned latest=IN_PROGRESS run=51981807449
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51980277710
- `genome-daily-pipeline.yml` owner=unassigned latest=FAILURE run=51966011595
- `ghcopilot-paper-monitor.yml` owner=unassigned latest=FAILURE run=51974900075

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T12:18:53Z `strategy-exploration.yml` run 51946676636
- 2026-12-26T15:09:46Z `genome-daily-pipeline.yml` run 51966011595
- 2026-12-26T16:10:34Z `daily-feed-summary.yml` run 51973218225
- 2026-12-26T16:10:50Z `claude-gainer-tracker.yml` run 51973250090
- 2026-12-26T16:11:51Z `sidecar-status-update.yml` run 51973376286
- 2026-12-26T16:14:44Z `audit-dashboard.yml` run 51973729643
- 2026-12-26T16:23:04Z `daily-top-picks-filter.yml` run 51974756020
- 2026-12-26T16:23:13Z `picks-now-live-pnl.yml` run 51974774242
- 2026-12-26T16:23:18Z `rapid-validation-CLAUDECODE_Feb152026.yml` run 51974784655
- 2026-12-26T16:24:15Z `ghcopilot-paper-monitor.yml` run 51974900075
- 2026-12-26T16:27:21Z `strategy-hub-db-publish.yml` run 51975267651
- 2026-12-26T16:27:30Z `spike-scanner.yml` run 51975285128
- 2026-12-26T16:32:11Z `strategy-funnel-hourly.yml` run 51975856359
- 2026-12-26T16:37:15Z `backfill.yml` run 51976467686
- 2026-12-26T16:38:22Z `mega-mutation-tracker.yml` run 51976596982
- 2026-12-26T16:41:02Z `dashboard-pick-trader.yml` run 51976917050
- 2026-12-26T16:45:48Z `live-monitor-refresh.yml` run 51977491247
- 2026-12-26T16:47:38Z `outcome-resolver.yml` run 51977712847
- 2026-12-26T16:51:45Z `what-worked-insights.yml` run 51978207411
- 2026-12-26T16:54:08Z `check-streamer-status.yml` run 51978490565
- 2026-12-26T16:55:34Z `crypto-ohlcv-refresh.yml` run 51978662851
- 2026-12-26T16:58:21Z `mysql-trading-sync.yml` run 51978981084
- 2026-12-26T17:05:47Z `deploy-battleground-ftp.yml` run 51979902749
- 2026-12-26T17:09:43Z `deploy-riseoftheclaw.yml` run 51980378024
- 2026-12-26T17:11:27Z `meme-scanner-v2.yml` run 51980594781
- 2026-12-26T17:13:20Z `deploy-findcryptopairs-ftp.yml` run 51980822951
- 2026-12-26T17:15:00Z `db-sync-tmp-reaper.yml` run 51981016833
- 2026-12-26T17:17:00Z `quan-engine-live.yml` run 51981262574
- 2026-12-26T17:19:11Z `low-score-tracker.yml` run 51981524752
- 2026-12-26T17:20:58Z `claudes-test-portfolios.yml` run 51981750454

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `claudes-test-portfolios.yml` run 51974530415 2026-12-26T16:21:13Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51974670128 2026-12-26T16:22:21Z branch=main - class LOW_IMPACT
- `sports-clv-closing-capture.yml` run 51974709878 2026-12-26T16:22:41Z branch=main - class RECURRING_BY_DESIGN
- `daily-top-picks-filter.yml` run 51974756020 2026-12-26T16:23:04Z branch=main - class NEEDS_LOG
- `picks-now-live-pnl.yml` run 51974774242 2026-12-26T16:23:13Z branch=main - class NEEDS_LOG
- `rapid-validation-CLAUDECODE_Feb152026.yml` run 51974784655 2026-12-26T16:23:18Z branch=main - class NEEDS_LOG
- `ghcopilot-paper-monitor.yml` run 51974900075 2026-12-26T16:24:15Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51974935112 2026-12-26T16:24:33Z branch=main - class NEEDS_LOG
- `strategy-hub-db-publish.yml` run 51975267651 2026-12-26T16:27:21Z branch=main - class NEEDS_LOG
- `spike-scanner.yml` run 51975285128 2026-12-26T16:27:30Z branch=main - class RESTORED
- `meme-scanner-v2.yml` run 51975727519 2026-12-26T16:31:09Z branch=main - class NEEDS_LOG
- `strategy-funnel-hourly.yml` run 51975856359 2026-12-26T16:32:11Z branch=main - class NEEDS_LOG
- `torontoevent-spike-scanner.yml` run 51976004891 2026-12-26T16:33:24Z branch=main - class RESTORED
- `db-sync-tmp-reaper.yml` run 51976280476 2026-12-26T16:35:40Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51976341519 2026-12-26T16:36:10Z branch=main - class RECURRING_BY_DESIGN
- `backfill.yml` run 51976467686 2026-12-26T16:37:15Z branch=main - class DEFECT_OPEN
- `mega-mutation-tracker.yml` run 51976596982 2026-12-26T16:38:22Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51976800485 2026-12-26T16:40:06Z branch=main - class NEEDS_LOG
- `dashboard-pick-trader.yml` run 51976917050 2026-12-26T16:41:02Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51977303102 2026-12-26T16:44:17Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51977491247 2026-12-26T16:45:48Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51977626012 2026-12-26T16:46:54Z branch=main - class NEEDS_LOG
- `outcome-resolver.yml` run 51977712847 2026-12-26T16:47:38Z branch=main - class NEEDS_LOG
- `claudes-test-portfolios.yml` run 51978030742 2026-12-26T16:50:17Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51978169357 2026-12-26T16:51:26Z branch=main - class LOW_IMPACT
- `what-worked-insights.yml` run 51978207411 2026-12-26T16:51:45Z branch=main - class NEEDS_LOG
- `deploy-riseoftheclaw.yml` run 51978450497 2026-12-26T16:53:48Z branch=main - class NEEDS_LOG
- `check-streamer-status.yml` run 51978490565 2026-12-26T16:54:08Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51978536287 2026-12-26T16:54:31Z branch=main - class NEEDS_LOG
- `crypto-ohlcv-refresh.yml` run 51978662851 2026-12-26T16:55:34Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51978716010 2026-12-26T16:56:01Z branch=main - class RECURRING_BY_DESIGN
- `mysql-trading-sync.yml` run 51978981084 2026-12-26T16:58:21Z branch=main - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 51979902749 2026-12-26T17:05:47Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51980255821 2026-12-26T17:08:42Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51980358385 2026-12-26T17:09:34Z branch=main - class RECURRING_BY_DESIGN
- `deploy-riseoftheclaw.yml` run 51980378024 2026-12-26T17:09:43Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51980594781 2026-12-26T17:11:27Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51980822951 2026-12-26T17:13:20Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51981016833 2026-12-26T17:15:00Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51981262574 2026-12-26T17:17:00Z branch=main - class NEEDS_LOG
- `low-score-tracker.yml` run 51981524752 2026-12-26T17:19:11Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
