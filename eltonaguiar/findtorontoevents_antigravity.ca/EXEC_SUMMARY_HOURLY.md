# Executive summary - full workflow coverage (2026-12-26T18:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 331; of those not green: 48
- scheduled `alpha-engine-fast.yml` PENDING run 51988057170 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51973729643 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `check-streamer-status.yml` RED run 51978490565 FAILURE
- scheduled `claude-gainer-tracker.yml` RED run 51973250090 FAILURE
- scheduled `claudes-test-portfolios.yml` RED run 51985249520 FAILURE
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51987438303 FAILURE
- scheduled `cross-aggregator.yml` PENDING run 51987010845 PENDING
- scheduled `crypto-ohlcv-refresh.yml` RED run 51978662851 FAILURE
- scheduled `crypto-winner-scan.yml` RED run 51987947020 FAILURE
- scheduled `daily-feed-summary.yml` RED run 51987840766 FAILURE
- scheduled `daily-top-picks-filter.yml` RED run 51974756020 FAILURE
- scheduled `dashboard-pick-trader.yml` RED run 51984126920 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` RED run 51988792048 FAILURE
- scheduled `deploy-health-watchdog.yml` RED run 51988304115 FAILURE
- scheduled `deploy-riseoftheclaw.yml` RED run 51988015144 FAILURE
- scheduled `feed-health.yml` RED run 51983915196 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51987896934 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51987980835 IN_PROGRESS
- scheduled `gha-workflow-census.yml` PENDING run 51988906404 IN_PROGRESS
- scheduled `ghcopilot-paper-monitor.yml` RED run 51982089141 FAILURE
- scheduled `hoffman-tracker.yml` RED run 51988495153 FAILURE
- scheduled `hub-sync.yml` PENDING run 51988021042 IN_PROGRESS
- scheduled `live-monitor-refresh.yml` RED run 51984710875 FAILURE
- scheduled `live_spike_trading.yml` PENDING run 51988092626 IN_PROGRESS
- scheduled `low-score-tracker.yml` RED run 51988792983 FAILURE
- scheduled `meme-scanner-v2.yml` RED run 51988213931 FAILURE
- scheduled `meta-strategy.yml` PENDING run 51988229087 PENDING
- scheduled `mysql-trading-sync.yml` RED run 51986193549 FAILURE
- scheduled `outcome-resolver.yml` RED run 51984970484 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-live-pnl.yml` RED run 51981927807 FAILURE
- scheduled `qa-market-validation.yml` RED run 51987573952 FAILURE
- scheduled `quan-engine-live.yml` RED run 51988537657 FAILURE
- scheduled `rapid-validation-CLAUDECODE_Feb152026.yml` RED run 51974784655 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `sidecar-status-update.yml` RED run 51973376286 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51989090639 IN_PROGRESS
- scheduled `spike-scanner.yml` RED run 51975285128 FAILURE
- scheduled `sports-clv-closing-capture.yml` RED run 51987979367 FAILURE
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `strategy-funnel-hourly.yml` RED run 51983105578 FAILURE
- scheduled `strategy-hub-db-publish.yml` RED run 51982471056 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` RED run 51985389043 FAILURE
- scheduled `what-worked-insights.yml` RED run 51978207411 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 379 |
| RED | 41 |
| PENDING | 10 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **403 of 458** (green, or non-green with an established cause). Still needing a log read: **55**.

## Changes since the previous check

- new RED: 8 - clean-ledger-v2-rebuild.yml, crypto-winner-scan.yml, deploy-health-watchdog.yml, feed-health.yml, hoffman-tracker.yml, qa-market-validation.yml, sports-clv-closing-capture.yml, torontoevent-deploy-riseoftheclaw.yml
- turned GREEN: 13 - alpha-engine-live.yml, asterdex-paper-trading.yml, backfill.yml, copy-trader-intelligence.yml, f821-gate.yml, fix-survival.yml, gha-log-archive.yml, guard-bare-git-add.yml
- newly pending: 6

## Active scheduled workflows needing attention: 45 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `claude-gainer-tracker.yml` | FIXED | 43384 |
| RED | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `crypto-ohlcv-refresh.yml` | NEEDS_LOG | - |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `daily-feed-summary.yml` | NEEDS_LOG | - |
| RED | `daily-top-picks-filter.yml` | NEEDS_LOG | - |
| RED | `dashboard-pick-trader.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-health-watchdog.yml` | NEEDS_LOG | - |
| RED | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| RED | `feed-health.yml` | NEEDS_LOG | - |
| RED | `ghcopilot-paper-monitor.yml` | NEEDS_LOG | - |
| RED | `hoffman-tracker.yml` | NEEDS_LOG | - |
| RED | `live-monitor-refresh.yml` | NEEDS_LOG | - |
| RED | `low-score-tracker.yml` | NEEDS_LOG | - |
| RED | `meme-scanner-v2.yml` | NEEDS_LOG | - |
| RED | `mysql-trading-sync.yml` | NEEDS_LOG | - |
| RED | `outcome-resolver.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| RED | `qa-market-validation.yml` | NEEDS_LOG | - |
| RED | `quan-engine-live.yml` | NEEDS_LOG | - |
| RED | `rapid-validation-CLAUDECODE_Feb152026.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `sidecar-status-update.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `strategy-funnel-hourly.yml` | NEEDS_LOG | - |
| RED | `strategy-hub-db-publish.yml` | NEEDS_LOG | - |
| RED | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| RED | `what-worked-insights.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `cross-aggregator.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-workflow-census.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 3 - `live_spike_trading.yml`, `spike-scanner.yml`, `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51988057170
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51973729643
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51978490565
- `claudes-test-portfolios.yml` owner=unassigned latest=FAILURE run=51985249520
- `cross-aggregator.yml` owner=unassigned latest=PENDING run=51987010845
- `crypto-ohlcv-refresh.yml` owner=unassigned latest=FAILURE run=51978662851
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51987947020
- `daily-feed-summary.yml` owner=unassigned latest=FAILURE run=51987840766
- `daily-top-picks-filter.yml` owner=unassigned latest=FAILURE run=51974756020
- `dashboard-pick-trader.yml` owner=unassigned latest=FAILURE run=51984126920
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=51988792048
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51988278894
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51988381401
- `deploy-health-watchdog.yml` owner=unassigned latest=FAILURE run=51988304115
- `deploy-riseoftheclaw.yml` owner=unassigned latest=FAILURE run=51988015144
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `feed-health.yml` owner=unassigned latest=FAILURE run=51983915196
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51987896934
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51987980835
- `gha-workflow-census.yml` owner=unassigned latest=IN_PROGRESS run=51988906404
- `ghcopilot-paper-monitor.yml` owner=unassigned latest=FAILURE run=51982089141

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T12:18:53Z `strategy-exploration.yml` run 51946676636
- 2026-12-26T16:10:50Z `claude-gainer-tracker.yml` run 51973250090
- 2026-12-26T16:11:51Z `sidecar-status-update.yml` run 51973376286
- 2026-12-26T16:14:44Z `audit-dashboard.yml` run 51973729643
- 2026-12-26T16:23:04Z `daily-top-picks-filter.yml` run 51974756020
- 2026-12-26T16:23:18Z `rapid-validation-CLAUDECODE_Feb152026.yml` run 51974784655
- 2026-12-26T16:27:30Z `spike-scanner.yml` run 51975285128
- 2026-12-26T16:51:45Z `what-worked-insights.yml` run 51978207411
- 2026-12-26T16:54:08Z `check-streamer-status.yml` run 51978490565
- 2026-12-26T16:55:34Z `crypto-ohlcv-refresh.yml` run 51978662851
- 2026-12-26T17:22:25Z `picks-now-live-pnl.yml` run 51981927807
- 2026-12-26T17:23:47Z `ghcopilot-paper-monitor.yml` run 51982089141
- 2026-12-26T17:27:01Z `strategy-hub-db-publish.yml` run 51982471056
- 2026-12-26T17:32:19Z `strategy-funnel-hourly.yml` run 51983105578
- 2026-12-26T17:39:08Z `feed-health.yml` run 51983915196
- 2026-12-26T17:40:52Z `dashboard-pick-trader.yml` run 51984126920
- 2026-12-26T17:45:42Z `live-monitor-refresh.yml` run 51984710875
- 2026-12-26T17:47:54Z `outcome-resolver.yml` run 51984970484
- 2026-12-26T17:50:12Z `claudes-test-portfolios.yml` run 51985249520
- 2026-12-26T17:51:20Z `torontoevent-deploy-riseoftheclaw.yml` run 51985389043
- 2026-12-26T17:58:13Z `mysql-trading-sync.yml` run 51986193549
- 2026-12-26T18:08:19Z `clean-ledger-v2-rebuild.yml` run 51987438303
- 2026-12-26T18:09:27Z `qa-market-validation.yml` run 51987573952
- 2026-12-26T18:11:36Z `daily-feed-summary.yml` run 51987840766
- 2026-12-26T18:12:27Z `crypto-winner-scan.yml` run 51987947020
- 2026-12-26T18:12:44Z `sports-clv-closing-capture.yml` run 51987979367
- 2026-12-26T18:13:01Z `deploy-riseoftheclaw.yml` run 51988015144
- 2026-12-26T18:14:37Z `meme-scanner-v2.yml` run 51988213931
- 2026-12-26T18:15:08Z `deploy-battleground-ftp.yml` run 51988278894
- 2026-12-26T18:15:18Z `deploy-health-watchdog.yml` run 51988304115
- 2026-12-26T18:15:55Z `deploy-findcryptopairs-ftp.yml` run 51988381401
- 2026-12-26T18:16:50Z `hoffman-tracker.yml` run 51988495153
- 2026-12-26T18:17:10Z `quan-engine-live.yml` run 51988537657
- 2026-12-26T18:19:15Z `db-sync-tmp-reaper.yml` run 51988792048
- 2026-12-26T18:19:16Z `low-score-tracker.yml` run 51988792983

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-deploy-riseoftheclaw.yml` run 51981883874 2026-12-26T17:22:03Z branch=main - class LOW_IMPACT
- `picks-now-live-pnl.yml` run 51981927807 2026-12-26T17:22:25Z branch=main - class NEEDS_LOG
- `ghcopilot-paper-monitor.yml` run 51982089141 2026-12-26T17:23:47Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51982188655 2026-12-26T17:24:38Z branch=main - class NEEDS_LOG
- `strategy-hub-db-publish.yml` run 51982471056 2026-12-26T17:27:01Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51982699241 2026-12-26T17:29:02Z branch=main - class RECURRING_BY_DESIGN
- `meme-scanner-v2.yml` run 51982993821 2026-12-26T17:31:24Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51983041173 2026-12-26T17:31:47Z branch=main - class NEEDS_LOG
- `strategy-funnel-hourly.yml` run 51983105578 2026-12-26T17:32:19Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51983510788 2026-12-26T17:35:41Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51983791221 2026-12-26T17:38:04Z branch=main - class RECURRING_BY_DESIGN
- `feed-health.yml` run 51983915196 2026-12-26T17:39:08Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51984021104 2026-12-26T17:40:03Z branch=main - class NEEDS_LOG
- `dashboard-pick-trader.yml` run 51984126920 2026-12-26T17:40:52Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51984537655 2026-12-26T17:44:17Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51984710875 2026-12-26T17:45:42Z branch=main - class NEEDS_LOG
- `outcome-resolver.yml` run 51984970484 2026-12-26T17:47:54Z branch=main - class NEEDS_LOG
- `claudes-test-portfolios.yml` run 51985249520 2026-12-26T17:50:12Z branch=main - class NEEDS_LOG
- `tribunal-runtime-gate.yml` run 51985343238 2026-12-26T17:50:57Z branch=fix/ml-reviver-disabled-gate-and-age-expiry - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51985389043 2026-12-26T17:51:20Z branch=main - class LOW_IMPACT
- `deploy-riseoftheclaw.yml` run 51985643976 2026-12-26T17:53:29Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51985830090 2026-12-26T17:55:05Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51986073379 2026-12-26T17:57:10Z branch=main - class RECURRING_BY_DESIGN
- `mysql-trading-sync.yml` run 51986193549 2026-12-26T17:58:13Z branch=main - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 51987347685 2026-12-26T18:07:34Z branch=main - class NEEDS_LOG
- `clean-ledger-v2-rebuild.yml` run 51987438303 2026-12-26T18:08:19Z branch=main - class WS_CLASS
- `qa-market-validation.yml` run 51987573952 2026-12-26T18:09:27Z branch=main - class NEEDS_LOG
- `daily-feed-summary.yml` run 51987840766 2026-12-26T18:11:36Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51987881809 2026-12-26T18:11:56Z branch=main - class NEEDS_LOG
- `crypto-winner-scan.yml` run 51987947020 2026-12-26T18:12:27Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51987979367 2026-12-26T18:12:44Z branch=main - class RECURRING_BY_DESIGN
- `deploy-riseoftheclaw.yml` run 51988015144 2026-12-26T18:13:01Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51988213931 2026-12-26T18:14:37Z branch=main - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 51988278894 2026-12-26T18:15:08Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51988304115 2026-12-26T18:15:18Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51988381401 2026-12-26T18:15:55Z branch=main - class NEEDS_LOG
- `hoffman-tracker.yml` run 51988495153 2026-12-26T18:16:50Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51988537657 2026-12-26T18:17:10Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51988792048 2026-12-26T18:19:15Z branch=main - class NEEDS_LOG
- `low-score-tracker.yml` run 51988792983 2026-12-26T18:19:16Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
