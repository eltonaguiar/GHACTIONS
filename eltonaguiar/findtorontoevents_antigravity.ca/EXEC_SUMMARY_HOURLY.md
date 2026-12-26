# Executive summary - full workflow coverage (2026-12-26T20:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 56
- scheduled `actions-failure-guardian.yml` RED run 51999809971 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 52002175705 IN_PROGRESS
- scheduled `alpha-engine-live.yml` RED run 51989675419 FAILURE
- scheduled `analyst-tracker.yml` PENDING run 52002812305 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52002730229 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52002527692 IN_PROGRESS
- scheduled `audit3-ledger.yml` RED run 51989761037 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `backfill.yml` RED run 51991006060 FAILURE
- scheduled `check-streamer-status.yml` RED run 51993003925 FAILURE
- scheduled `ci-tests.yml` PENDING run 52003263308 IN_PROGRESS
- scheduled `claudes-test-portfolios.yml` RED run 51999715377 FAILURE
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51987438303 FAILURE
- scheduled `cross-aggregator.yml` PENDING run 52001324827 PENDING
- scheduled `crypto-ohlcv-refresh.yml` RED run 51978662851 FAILURE
- scheduled `crypto-winner-scan.yml` RED run 51987947020 FAILURE
- scheduled `daily-feed-summary.yml` RED run 52002008209 FAILURE
- scheduled `daily-top-picks-filter.yml` RED run 51974756020 FAILURE
- scheduled `dashboard-pick-trader.yml` RED run 51998648560 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` RED run 52002858597 FAILURE
- scheduled `deploy-riseoftheclaw.yml` RED run 52002136694 FAILURE
- scheduled `feed-health.yml` RED run 51998443884 FAILURE
- scheduled `forward-observations-ingest.yml` CANCELLED run 51991702211 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 52002036058 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` RED run 51987980835 FAILURE
- scheduled `gha-summary-report.yml` RED run 51992706051 FAILURE
- scheduled `ghcopilot-paper-monitor.yml` RED run 51996626003 FAILURE
- scheduled `goldmine-tracker.yml` RED run 51990928230 FAILURE
- scheduled `hoffman-tracker.yml` RED run 51988495153 FAILURE
- scheduled `live-cache-header-guard.yml` RED run 51992576124 FAILURE
- scheduled `live-monitor-refresh.yml` RED run 51999196643 FAILURE
- scheduled `live_spike_trading.yml` PENDING run 52002272000 IN_PROGRESS
- scheduled `low-score-tracker.yml` RED run 52003104360 FAILURE
- scheduled `mega-mutation-tracker.yml` RED run 51998360489 FAILURE
- scheduled `meme-scanner-v2.yml` RED run 52002437526 FAILURE
- scheduled `mirror-site.yml` RED run 51989685484 FAILURE
- scheduled `ml-gatekeeper-train-ab.yml` RED run 51998785755 FAILURE
- scheduled `mysql-trading-sync.yml` RED run 52000647587 FAILURE
- scheduled `outcome-resolver.yml` RED run 51999470165 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-live-pnl.yml` RED run 51996413240 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `quan-engine-live.yml` RED run 52002852647 FAILURE
- scheduled `rapid-validation-CLAUDECODE_Feb152026.yml` RED run 51974784655 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52003460101 IN_PROGRESS
- scheduled `spike-scanner.yml` RED run 51989839092 FAILURE
- scheduled `sports-clv-closing-capture.yml` PENDING run 52003446759 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `strategy-funnel-hourly.yml` RED run 51997629088 FAILURE
- scheduled `strategy-hub-db-publish.yml` RED run 51996980042 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` RED run 51999837530 FAILURE
- scheduled `what-worked-insights.yml` RED run 51978207411 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 372 |
| RED | 46 |
| PENDING | 11 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **398 of 458** (green, or non-green with an established cause). Still needing a log read: **60**.

## Changes since the previous check

- new RED: 5 - actions-failure-guardian.yml, claudes-test-portfolios.yml, feed-health.yml, ml-gatekeeper-train-ab.yml, torontoevent-deploy-riseoftheclaw.yml
- turned GREEN: 7 - claude-gainer-tracker.yml, copy-trader-intelligence.yml, deploy-battleground-ftp.yml, gha-log-archive.yml, qa-market-validation.yml, sidecar-status-update.yml, torontoevent-rapid-validation.yml
- newly pending: 5

## Active scheduled workflows needing attention: 53 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| RED | `alpha-engine-live.yml` | NEEDS_LOG | - |
| RED | `audit3-ledger.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `crypto-ohlcv-refresh.yml` | NEEDS_LOG | - |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `daily-feed-summary.yml` | NEEDS_LOG | - |
| RED | `daily-top-picks-filter.yml` | NEEDS_LOG | - |
| RED | `dashboard-pick-trader.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| RED | `feed-health.yml` | NEEDS_LOG | - |
| RED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| RED | `gha-summary-report.yml` | FIXED_PR | 43384 |
| RED | `ghcopilot-paper-monitor.yml` | NEEDS_LOG | - |
| RED | `goldmine-tracker.yml` | EXTERNAL | none |
| RED | `hoffman-tracker.yml` | NEEDS_LOG | - |
| RED | `live-cache-header-guard.yml` | NEEDS_LOG | - |
| RED | `live-monitor-refresh.yml` | NEEDS_LOG | - |
| RED | `low-score-tracker.yml` | NEEDS_LOG | - |
| RED | `mega-mutation-tracker.yml` | NEEDS_LOG | - |
| RED | `meme-scanner-v2.yml` | NEEDS_LOG | - |
| RED | `mirror-site.yml` | NEEDS_LOG | - |
| RED | `ml-gatekeeper-train-ab.yml` | NEEDS_LOG | - |
| RED | `mysql-trading-sync.yml` | NEEDS_LOG | - |
| RED | `outcome-resolver.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| RED | `picks-now-refresh.yml` | NEEDS_LOG | - |
| RED | `quan-engine-live.yml` | NEEDS_LOG | - |
| RED | `rapid-validation-CLAUDECODE_Feb152026.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `strategy-funnel-hourly.yml` | NEEDS_LOG | - |
| RED | `strategy-hub-db-publish.yml` | NEEDS_LOG | - |
| RED | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| RED | `what-worked-insights.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `cross-aggregator.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 3 - `live_spike_trading.yml`, `spike-scanner.yml`, `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- `gha-summary-report.yml` PR #2557 - latest main run FAILURE (2026-12-26T18:51:38Z)

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=FAILURE run=51999809971
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52002175705
- `alpha-engine-live.yml` owner=unassigned latest=FAILURE run=51989675419
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52002812305
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52002730229
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52002527692
- `audit3-ledger.yml` owner=unassigned latest=FAILURE run=51989761037
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51993003925
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=52003263308
- `claudes-test-portfolios.yml` owner=unassigned latest=FAILURE run=51999715377
- `cross-aggregator.yml` owner=unassigned latest=PENDING run=52001324827
- `crypto-ohlcv-refresh.yml` owner=unassigned latest=FAILURE run=51978662851
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51987947020
- `daily-feed-summary.yml` owner=unassigned latest=FAILURE run=52002008209
- `daily-top-picks-filter.yml` owner=unassigned latest=FAILURE run=51974756020
- `dashboard-pick-trader.yml` owner=unassigned latest=FAILURE run=51998648560
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=52002858597
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=52002573182
- `deploy-riseoftheclaw.yml` owner=unassigned latest=FAILURE run=52002136694
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `feed-health.yml` owner=unassigned latest=FAILURE run=51998443884

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T12:18:53Z `strategy-exploration.yml` run 51946676636
- 2026-12-26T16:23:04Z `daily-top-picks-filter.yml` run 51974756020
- 2026-12-26T16:23:18Z `rapid-validation-CLAUDECODE_Feb152026.yml` run 51974784655
- 2026-12-26T16:51:45Z `what-worked-insights.yml` run 51978207411
- 2026-12-26T16:55:34Z `crypto-ohlcv-refresh.yml` run 51978662851
- 2026-12-26T18:08:19Z `clean-ledger-v2-rebuild.yml` run 51987438303
- 2026-12-26T18:12:27Z `crypto-winner-scan.yml` run 51987947020
- 2026-12-26T18:12:44Z `genome-daily-pipeline.yml` run 51987980835
- 2026-12-26T18:16:50Z `hoffman-tracker.yml` run 51988495153
- 2026-12-26T18:26:24Z `alpha-engine-live.yml` run 51989675419
- 2026-12-26T18:26:29Z `mirror-site.yml` run 51989685484
- 2026-12-26T18:27:06Z `audit3-ledger.yml` run 51989761037
- 2026-12-26T18:27:47Z `spike-scanner.yml` run 51989839092
- 2026-12-26T18:31:22Z `picks-now-refresh.yml` run 51990274676
- 2026-12-26T18:36:43Z `goldmine-tracker.yml` run 51990928230
- 2026-12-26T18:37:23Z `backfill.yml` run 51991006060
- 2026-12-26T18:50:33Z `live-cache-header-guard.yml` run 51992576124
- 2026-12-26T18:51:38Z `gha-summary-report.yml` run 51992706051
- 2026-12-26T18:54:08Z `check-streamer-status.yml` run 51993003925
- 2026-12-26T19:22:17Z `picks-now-live-pnl.yml` run 51996413240
- 2026-12-26T19:24:05Z `ghcopilot-paper-monitor.yml` run 51996626003
- 2026-12-26T19:27:04Z `strategy-hub-db-publish.yml` run 51996980042
- 2026-12-26T19:32:29Z `strategy-funnel-hourly.yml` run 51997629088
- 2026-12-26T19:38:38Z `mega-mutation-tracker.yml` run 51998360489
- 2026-12-26T19:39:22Z `feed-health.yml` run 51998443884
- 2026-12-26T19:41:04Z `dashboard-pick-trader.yml` run 51998648560
- 2026-12-26T19:42:13Z `ml-gatekeeper-train-ab.yml` run 51998785755
- 2026-12-26T19:45:42Z `live-monitor-refresh.yml` run 51999196643
- 2026-12-26T19:48:04Z `outcome-resolver.yml` run 51999470165
- 2026-12-26T19:50:12Z `claudes-test-portfolios.yml` run 51999715377
- 2026-12-26T19:50:59Z `actions-failure-guardian.yml` run 51999809971
- 2026-12-26T19:51:13Z `torontoevent-deploy-riseoftheclaw.yml` run 51999837530
- 2026-12-26T19:58:27Z `mysql-trading-sync.yml` run 52000647587
- 2026-12-26T20:09:47Z `daily-feed-summary.yml` run 52002008209
- 2026-12-26T20:10:48Z `deploy-riseoftheclaw.yml` run 52002136694
- 2026-12-26T20:13:17Z `meme-scanner-v2.yml` run 52002437526
- 2026-12-26T20:14:25Z `deploy-findcryptopairs-ftp.yml` run 52002573182
- 2026-12-26T20:16:43Z `quan-engine-live.yml` run 52002852647
- 2026-12-26T20:16:46Z `db-sync-tmp-reaper.yml` run 52002858597
- 2026-12-26T20:18:50Z `low-score-tracker.yml` run 52003104360

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-deploy-riseoftheclaw.yml` run 51996364291 2026-12-26T19:21:53Z branch=main - class LOW_IMPACT
- `picks-now-live-pnl.yml` run 51996413240 2026-12-26T19:22:17Z branch=main - class NEEDS_LOG
- `ghcopilot-paper-monitor.yml` run 51996626003 2026-12-26T19:24:05Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51996644700 2026-12-26T19:24:14Z branch=main - class NEEDS_LOG
- `strategy-hub-db-publish.yml` run 51996980042 2026-12-26T19:27:04Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51997116508 2026-12-26T19:28:16Z branch=main - class RECURRING_BY_DESIGN
- `meme-scanner-v2.yml` run 51997486515 2026-12-26T19:31:18Z branch=main - class NEEDS_LOG
- `strategy-funnel-hourly.yml` run 51997629088 2026-12-26T19:32:29Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51998032923 2026-12-26T19:35:48Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51998223967 2026-12-26T19:37:27Z branch=main - class RECURRING_BY_DESIGN
- `mega-mutation-tracker.yml` run 51998360489 2026-12-26T19:38:38Z branch=main - class NEEDS_LOG
- `feed-health.yml` run 51998443884 2026-12-26T19:39:22Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51998538782 2026-12-26T19:40:10Z branch=main - class NEEDS_LOG
- `dashboard-pick-trader.yml` run 51998648560 2026-12-26T19:41:04Z branch=main - class NEEDS_LOG
- `ml-gatekeeper-train-ab.yml` run 51998785755 2026-12-26T19:42:13Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51999058889 2026-12-26T19:44:35Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51999196643 2026-12-26T19:45:42Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51999300312 2026-12-26T19:46:36Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51999360598 2026-12-26T19:47:07Z branch=main - class RECURRING_BY_DESIGN
- `outcome-resolver.yml` run 51999470165 2026-12-26T19:48:04Z branch=main - class NEEDS_LOG
- `claudes-test-portfolios.yml` run 51999715377 2026-12-26T19:50:12Z branch=main - class NEEDS_LOG
- `actions-failure-guardian.yml` run 51999809971 2026-12-26T19:50:59Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51999837530 2026-12-26T19:51:13Z branch=main - class LOW_IMPACT
- `deploy-riseoftheclaw.yml` run 52000093764 2026-12-26T19:53:28Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 52000224960 2026-12-26T19:54:38Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 52000455183 2026-12-26T19:56:40Z branch=main - class RECURRING_BY_DESIGN
- `mysql-trading-sync.yml` run 52000647587 2026-12-26T19:58:27Z branch=main - class NEEDS_LOG
- `daily-feed-summary.yml` run 52002008209 2026-12-26T20:09:47Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 52002021780 2026-12-26T20:09:54Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 52002132694 2026-12-26T20:10:46Z branch=main - class RECURRING_BY_DESIGN
- `deploy-riseoftheclaw.yml` run 52002136694 2026-12-26T20:10:48Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 52002437526 2026-12-26T20:13:17Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 52002573182 2026-12-26T20:14:25Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 52002852647 2026-12-26T20:16:43Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 52002858597 2026-12-26T20:16:46Z branch=main - class NEEDS_LOG
- `low-score-tracker.yml` run 52003104360 2026-12-26T20:18:50Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- `gha-summary-report.yml` blob ABSENT on main

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
