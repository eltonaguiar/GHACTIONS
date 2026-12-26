# Executive summary - full workflow coverage (2026-12-26T16:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 46
- scheduled `alpha-engine-fast.yml` PENDING run 51973397116 IN_PROGRESS
- scheduled `alpha-engine-live.yml` RED run 51960949372 FAILURE
- scheduled `analyst-tracker.yml` PENDING run 51973930708 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51973830405 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51973729643 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `backfill.yml` RED run 51962307420 FAILURE
- scheduled `check-streamer-status.yml` RED run 51964148273 FAILURE
- scheduled `ci-tests.yml` PENDING run 51974375220 IN_PROGRESS
- scheduled `claude-gainer-tracker.yml` RED run 51973250090 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 51974530415 IN_PROGRESS
- scheduled `cross-aggregator.yml` PENDING run 51972461558 IN_PROGRESS
- scheduled `daily-feed-summary.yml` RED run 51973218225 FAILURE
- scheduled `dashboard-pick-trader.yml` RED run 51969743833 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` RED run 51974034038 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51972767197 FAILURE
- scheduled `deploy-riseoftheclaw.yml` RED run 51973382610 FAILURE
- scheduled `ema-retracement-scan.yml` CANCELLED run 51970389623 CANCELLED
- scheduled `feed-health.yml` RED run 51969517978 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51973226726 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` RED run 51966011595 FAILURE
- scheduled `gha-log-archive.yml` PENDING run 51974578008 QUEUED
- scheduled `ghcopilot-paper-monitor.yml` RED run 51967734162 FAILURE
- scheduled `live-monitor-refresh.yml` RED run 51970273704 FAILURE
- scheduled `live_spike_trading.yml` PENDING run 51973455169 IN_PROGRESS
- scheduled `low-score-tracker.yml` RED run 51974212940 FAILURE
- scheduled `mega-mutation-tracker.yml` RED run 51969375304 FAILURE
- scheduled `meme-scanner-v2.yml` RED run 51973568189 FAILURE
- scheduled `mysql-trading-sync.yml` RED run 51971717470 FAILURE
- scheduled `outcome-resolver.yml` RED run 51970484763 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-live-pnl.yml` RED run 51967542318 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 51972990803 IN_PROGRESS
- scheduled `quan-engine-live.yml` RED run 51973965516 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `sidecar-status-update.yml` RED run 51973376286 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51974556918 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` RED run 51973387313 FAILURE
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `strategy-funnel-hourly.yml` RED run 51968708882 FAILURE
- scheduled `strategy-hub-db-publish.yml` RED run 51968082909 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` RED run 51970933762 FAILURE
- scheduled `torontoevent-spike-scanner.yml` RED run 51972644679 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 382 |
| RED | 34 |
| PENDING | 13 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **407 of 458** (green, or non-green with an established cause). Still needing a log read: **51**.

## Changes since the previous check

- new RED: 9 - claude-gainer-tracker.yml, daily-feed-summary.yml, ghcopilot-paper-monitor.yml, mega-mutation-tracker.yml, picks-now-live-pnl.yml, sidecar-status-update.yml, strategy-funnel-hourly.yml, torontoevent-deploy-riseoftheclaw.yml
- turned GREEN: 1 - copy-trader-intelligence.yml
- newly pending: 7

## Active scheduled workflows needing attention: 43 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-live.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `claude-gainer-tracker.yml` | FIXED | 43384 |
| RED | `daily-feed-summary.yml` | NEEDS_LOG | - |
| RED | `dashboard-pick-trader.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| RED | `feed-health.yml` | NEEDS_LOG | - |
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
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `sidecar-status-update.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `strategy-funnel-hourly.yml` | NEEDS_LOG | - |
| RED | `strategy-hub-db-publish.yml` | NEEDS_LOG | - |
| RED | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `cross-aggregator.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `ema-retracement-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 3 - `live_spike_trading.yml`, `sports-clv-closing-capture.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51973397116
- `alpha-engine-live.yml` owner=unassigned latest=FAILURE run=51960949372
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51973930708
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51973830405
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51973729643
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51964148273
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51974375220
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51974530415
- `cross-aggregator.yml` owner=unassigned latest=IN_PROGRESS run=51972461558
- `daily-feed-summary.yml` owner=unassigned latest=FAILURE run=51973218225
- `dashboard-pick-trader.yml` owner=unassigned latest=FAILURE run=51969743833
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=51974034038
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51972767197
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51973737141
- `deploy-riseoftheclaw.yml` owner=unassigned latest=FAILURE run=51973382610
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `ema-retracement-scan.yml` owner=unassigned latest=CANCELLED run=51970389623
- `feed-health.yml` owner=unassigned latest=FAILURE run=51969517978
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51973226726
- `genome-daily-pipeline.yml` owner=unassigned latest=FAILURE run=51966011595
- `ghcopilot-paper-monitor.yml` owner=unassigned latest=FAILURE run=51967734162

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T12:18:53Z `strategy-exploration.yml` run 51946676636
- 2026-12-26T14:25:51Z `alpha-engine-live.yml` run 51960949372
- 2026-12-26T14:37:40Z `backfill.yml` run 51962307420
- 2026-12-26T14:53:53Z `check-streamer-status.yml` run 51964148273
- 2026-12-26T15:09:46Z `genome-daily-pipeline.yml` run 51966011595
- 2026-12-26T15:22:28Z `picks-now-live-pnl.yml` run 51967542318
- 2026-12-26T15:24:07Z `ghcopilot-paper-monitor.yml` run 51967734162
- 2026-12-26T15:27:06Z `strategy-hub-db-publish.yml` run 51968082909
- 2026-12-26T15:32:26Z `strategy-funnel-hourly.yml` run 51968708882
- 2026-12-26T15:38:08Z `mega-mutation-tracker.yml` run 51969375304
- 2026-12-26T15:39:23Z `feed-health.yml` run 51969517978
- 2026-12-26T15:41:17Z `dashboard-pick-trader.yml` run 51969743833
- 2026-12-26T15:45:47Z `live-monitor-refresh.yml` run 51970273704
- 2026-12-26T15:47:35Z `outcome-resolver.yml` run 51970484763
- 2026-12-26T15:51:24Z `torontoevent-deploy-riseoftheclaw.yml` run 51970933762
- 2026-12-26T15:58:13Z `mysql-trading-sync.yml` run 51971717470
- 2026-12-26T16:05:52Z `torontoevent-spike-scanner.yml` run 51972644679
- 2026-12-26T16:06:54Z `deploy-battleground-ftp.yml` run 51972767197
- 2026-12-26T16:10:34Z `daily-feed-summary.yml` run 51973218225
- 2026-12-26T16:10:50Z `claude-gainer-tracker.yml` run 51973250090
- 2026-12-26T16:11:51Z `sidecar-status-update.yml` run 51973376286
- 2026-12-26T16:11:54Z `deploy-riseoftheclaw.yml` run 51973382610
- 2026-12-26T16:11:57Z `sports-clv-closing-capture.yml` run 51973387313
- 2026-12-26T16:13:25Z `meme-scanner-v2.yml` run 51973568189
- 2026-12-26T16:14:48Z `deploy-findcryptopairs-ftp.yml` run 51973737141
- 2026-12-26T16:16:38Z `quan-engine-live.yml` run 51973965516
- 2026-12-26T16:17:12Z `db-sync-tmp-reaper.yml` run 51974034038
- 2026-12-26T16:18:40Z `low-score-tracker.yml` run 51974212940

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `claudes-test-portfolios.yml` run 51967397634 2026-12-26T15:21:16Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51967484766 2026-12-26T15:21:59Z branch=main - class LOW_IMPACT
- `picks-now-live-pnl.yml` run 51967542318 2026-12-26T15:22:28Z branch=main - class NEEDS_LOG
- `ghcopilot-paper-monitor.yml` run 51967734162 2026-12-26T15:24:07Z branch=main - class NEEDS_LOG
- `strategy-hub-db-publish.yml` run 51968082909 2026-12-26T15:27:06Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51968561393 2026-12-26T15:31:12Z branch=main - class NEEDS_LOG
- `strategy-funnel-hourly.yml` run 51968708882 2026-12-26T15:32:26Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51969115180 2026-12-26T15:35:52Z branch=main - class NEEDS_LOG
- `mega-mutation-tracker.yml` run 51969375304 2026-12-26T15:38:08Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51969459414 2026-12-26T15:38:53Z branch=main - class RECURRING_BY_DESIGN
- `feed-health.yml` run 51969517978 2026-12-26T15:39:23Z branch=main - class NEEDS_LOG
- `dashboard-pick-trader.yml` run 51969743833 2026-12-26T15:41:17Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51970167288 2026-12-26T15:44:56Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51970273704 2026-12-26T15:45:47Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51970339234 2026-12-26T15:46:20Z branch=main - class NEEDS_LOG
- `outcome-resolver.yml` run 51970484763 2026-12-26T15:47:35Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51970598580 2026-12-26T15:48:34Z branch=main - class RECURRING_BY_DESIGN
- `claudes-test-portfolios.yml` run 51970765281 2026-12-26T15:50:01Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51970933762 2026-12-26T15:51:24Z branch=main - class LOW_IMPACT
- `deploy-riseoftheclaw.yml` run 51971202815 2026-12-26T15:53:44Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51971252936 2026-12-26T15:54:09Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51971664389 2026-12-26T15:57:45Z branch=main - class RECURRING_BY_DESIGN
- `mysql-trading-sync.yml` run 51971717470 2026-12-26T15:58:13Z branch=main - class NEEDS_LOG
- `torontoevent-spike-scanner.yml` run 51972644679 2026-12-26T16:05:52Z branch=main - class RESTORED
- `deploy-battleground-ftp.yml` run 51972767197 2026-12-26T16:06:54Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51973209636 2026-12-26T16:10:30Z branch=main - class NEEDS_LOG
- `daily-feed-summary.yml` run 51973218225 2026-12-26T16:10:34Z branch=main - class NEEDS_LOG
- `claude-gainer-tracker.yml` run 51973250090 2026-12-26T16:10:50Z branch=main - class FIXED
- `sidecar-status-update.yml` run 51973376286 2026-12-26T16:11:51Z branch=main - class NEEDS_LOG
- `deploy-riseoftheclaw.yml` run 51973382610 2026-12-26T16:11:54Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51973387313 2026-12-26T16:11:57Z branch=main - class RECURRING_BY_DESIGN
- `meme-scanner-v2.yml` run 51973568189 2026-12-26T16:13:25Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51973737141 2026-12-26T16:14:48Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51973965516 2026-12-26T16:16:38Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51974034038 2026-12-26T16:17:12Z branch=main - class NEEDS_LOG
- `low-score-tracker.yml` run 51974212940 2026-12-26T16:18:40Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
