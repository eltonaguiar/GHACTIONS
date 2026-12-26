# Executive summary - full workflow coverage (2026-12-26T19:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 56
- scheduled `alpha-engine-live.yml` RED run 51989675419 FAILURE
- scheduled `asterdex-paper-trading.yml` PENDING run 51995645750 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51973729643 FAILURE
- scheduled `audit3-ledger.yml` RED run 51989761037 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `backfill.yml` RED run 51991006060 FAILURE
- scheduled `check-streamer-status.yml` RED run 51993003925 FAILURE
- scheduled `claude-gainer-tracker.yml` RED run 51973250090 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 51996227678 IN_PROGRESS
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51987438303 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51993378138 IN_PROGRESS
- scheduled `cross-aggregator.yml` PENDING run 51994109277 PENDING
- scheduled `crypto-ohlcv-refresh.yml` RED run 51978662851 FAILURE
- scheduled `crypto-winner-scan.yml` RED run 51987947020 FAILURE
- scheduled `daily-feed-summary.yml` RED run 51987840766 FAILURE
- scheduled `daily-top-picks-filter.yml` RED run 51974756020 FAILURE
- scheduled `dashboard-pick-trader.yml` RED run 51991470138 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` RED run 51995468949 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51994380608 FAILURE
- scheduled `deploy-riseoftheclaw.yml` RED run 51994818199 FAILURE
- scheduled `forward-observations-ingest.yml` CANCELLED run 51991702211 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51994737583 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` RED run 51987980835 FAILURE
- scheduled `gha-log-archive.yml` PENDING run 51996252262 IN_PROGRESS
- scheduled `gha-summary-report.yml` RED run 51992706051 FAILURE
- scheduled `ghcopilot-paper-monitor.yml` RED run 51989497561 FAILURE
- scheduled `goldmine-tracker.yml` RED run 51990928230 FAILURE
- scheduled `hoffman-tracker.yml` RED run 51988495153 FAILURE
- scheduled `live-cache-header-guard.yml` RED run 51992576124 FAILURE
- scheduled `live-monitor-refresh.yml` RED run 51992034969 FAILURE
- scheduled `low-score-tracker.yml` RED run 51996017588 FAILURE
- scheduled `mega-mutation-tracker.yml` RED run 51991090896 FAILURE
- scheduled `meme-scanner-v2.yml` RED run 51995023524 FAILURE
- scheduled `mirror-site.yml` RED run 51989685484 FAILURE
- scheduled `mysql-trading-sync.yml` RED run 51993522252 FAILURE
- scheduled `outcome-resolver.yml` RED run 51992262700 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-live-pnl.yml` RED run 51989365401 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `qa-market-validation.yml` RED run 51994527079 FAILURE
- scheduled `quan-engine-live.yml` RED run 51995764458 FAILURE
- scheduled `rapid-validation-CLAUDECODE_Feb152026.yml` RED run 51974784655 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `sidecar-status-update.yml` RED run 51973376286 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51996240398 IN_PROGRESS
- scheduled `spike-scanner.yml` RED run 51989839092 FAILURE
- scheduled `sports-clv-closing-capture.yml` PENDING run 51996005732 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `strategy-funnel-hourly.yml` RED run 51990443768 FAILURE
- scheduled `strategy-hub-db-publish.yml` RED run 51989800778 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51996364291 IN_PROGRESS
- scheduled `torontoevent-rapid-validation.yml` RED run 51993717571 FAILURE
- scheduled `what-worked-insights.yml` RED run 51978207411 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 372 |
| RED | 47 |
| PENDING | 9 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **401 of 458** (green, or non-green with an established cause). Still needing a log read: **57**.

## Changes since the previous check

- new RED: 11 - alpha-engine-live.yml, audit3-ledger.yml, backfill.yml, genome-daily-pipeline.yml, gha-summary-report.yml, goldmine-tracker.yml, live-cache-header-guard.yml, mega-mutation-tracker.yml
- turned GREEN: 7 - alpha-engine-fast.yml, deploy-health-watchdog.yml, feed-health.yml, gha-workflow-census.yml, hub-sync.yml, live_spike_trading.yml, meta-strategy.yml
- newly pending: 6

## Active scheduled workflows needing attention: 54 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-live.yml` | NEEDS_LOG | - |
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `audit3-ledger.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `claude-gainer-tracker.yml` | FIXED | 43384 |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `crypto-ohlcv-refresh.yml` | NEEDS_LOG | - |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `daily-feed-summary.yml` | NEEDS_LOG | - |
| RED | `daily-top-picks-filter.yml` | NEEDS_LOG | - |
| RED | `dashboard-pick-trader.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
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
| RED | `mysql-trading-sync.yml` | NEEDS_LOG | - |
| RED | `outcome-resolver.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| RED | `picks-now-refresh.yml` | NEEDS_LOG | - |
| RED | `qa-market-validation.yml` | NEEDS_LOG | - |
| RED | `quan-engine-live.yml` | NEEDS_LOG | - |
| RED | `rapid-validation-CLAUDECODE_Feb152026.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `sidecar-status-update.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `strategy-funnel-hourly.yml` | NEEDS_LOG | - |
| RED | `strategy-hub-db-publish.yml` | NEEDS_LOG | - |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| RED | `what-worked-insights.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `cross-aggregator.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `spike-scanner.yml`, `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- `gha-summary-report.yml` PR #2557 - latest main run FAILURE (2026-12-26T18:51:38Z)

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=FAILURE run=51989675419
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51995645750
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51973729643
- `audit3-ledger.yml` owner=unassigned latest=FAILURE run=51989761037
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51993003925
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51996227678
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51993378138
- `cross-aggregator.yml` owner=unassigned latest=PENDING run=51994109277
- `crypto-ohlcv-refresh.yml` owner=unassigned latest=FAILURE run=51978662851
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51987947020
- `daily-feed-summary.yml` owner=unassigned latest=FAILURE run=51987840766
- `daily-top-picks-filter.yml` owner=unassigned latest=FAILURE run=51974756020
- `dashboard-pick-trader.yml` owner=unassigned latest=FAILURE run=51991470138
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=51995468949
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51994380608
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51995201917
- `deploy-riseoftheclaw.yml` owner=unassigned latest=FAILURE run=51994818199
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `forward-observations-ingest.yml` owner=unassigned latest=CANCELLED run=51991702211
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51994737583
- `genome-daily-pipeline.yml` owner=unassigned latest=FAILURE run=51987980835

## Workflow class with an unresolved mechanism (needs runner access)

- 3 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, deploy-competition-to-site.yml, torontoevent-rapid-validation.yml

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
- 2026-12-26T16:51:45Z `what-worked-insights.yml` run 51978207411
- 2026-12-26T16:55:34Z `crypto-ohlcv-refresh.yml` run 51978662851
- 2026-12-26T18:08:19Z `clean-ledger-v2-rebuild.yml` run 51987438303
- 2026-12-26T18:11:36Z `daily-feed-summary.yml` run 51987840766
- 2026-12-26T18:12:27Z `crypto-winner-scan.yml` run 51987947020
- 2026-12-26T18:12:44Z `genome-daily-pipeline.yml` run 51987980835
- 2026-12-26T18:16:50Z `hoffman-tracker.yml` run 51988495153
- 2026-12-26T18:23:54Z `picks-now-live-pnl.yml` run 51989365401
- 2026-12-26T18:24:59Z `ghcopilot-paper-monitor.yml` run 51989497561
- 2026-12-26T18:26:24Z `alpha-engine-live.yml` run 51989675419
- 2026-12-26T18:26:29Z `mirror-site.yml` run 51989685484
- 2026-12-26T18:27:06Z `audit3-ledger.yml` run 51989761037
- 2026-12-26T18:27:26Z `strategy-hub-db-publish.yml` run 51989800778
- 2026-12-26T18:27:47Z `spike-scanner.yml` run 51989839092
- 2026-12-26T18:31:22Z `picks-now-refresh.yml` run 51990274676
- 2026-12-26T18:32:44Z `strategy-funnel-hourly.yml` run 51990443768
- 2026-12-26T18:36:43Z `goldmine-tracker.yml` run 51990928230
- 2026-12-26T18:37:23Z `backfill.yml` run 51991006060
- 2026-12-26T18:38:06Z `mega-mutation-tracker.yml` run 51991090896
- 2026-12-26T18:41:16Z `dashboard-pick-trader.yml` run 51991470138
- 2026-12-26T18:46:00Z `live-monitor-refresh.yml` run 51992034969
- 2026-12-26T18:47:56Z `outcome-resolver.yml` run 51992262700
- 2026-12-26T18:50:33Z `live-cache-header-guard.yml` run 51992576124
- 2026-12-26T18:51:38Z `gha-summary-report.yml` run 51992706051
- 2026-12-26T18:54:08Z `check-streamer-status.yml` run 51993003925
- 2026-12-26T18:58:36Z `mysql-trading-sync.yml` run 51993522252
- 2026-12-26T19:00:15Z `torontoevent-rapid-validation.yml` run 51993717571
- 2026-12-26T19:05:31Z `deploy-battleground-ftp.yml` run 51994380608
- 2026-12-26T19:06:44Z `qa-market-validation.yml` run 51994527079
- 2026-12-26T19:09:07Z `deploy-riseoftheclaw.yml` run 51994818199
- 2026-12-26T19:10:46Z `meme-scanner-v2.yml` run 51995023524
- 2026-12-26T19:12:15Z `deploy-findcryptopairs-ftp.yml` run 51995201917
- 2026-12-26T19:14:33Z `db-sync-tmp-reaper.yml` run 51995468949
- 2026-12-26T19:17:01Z `quan-engine-live.yml` run 51995764458
- 2026-12-26T19:19:06Z `low-score-tracker.yml` run 51996017588

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `claudes-test-portfolios.yml` run 51989088260 2026-12-26T18:21:37Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51989286548 2026-12-26T18:23:14Z branch=main - class LOW_IMPACT
- `picks-now-live-pnl.yml` run 51989365401 2026-12-26T18:23:54Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51989457258 2026-12-26T18:24:38Z branch=main - class NEEDS_LOG
- `ghcopilot-paper-monitor.yml` run 51989497561 2026-12-26T18:24:59Z branch=main - class NEEDS_LOG
- `alpha-engine-live.yml` run 51989675419 2026-12-26T18:26:24Z branch=main - class NEEDS_LOG
- `mirror-site.yml` run 51989685484 2026-12-26T18:26:29Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51989731381 2026-12-26T18:26:51Z branch=main - class NEEDS_LOG
- `audit3-ledger.yml` run 51989761037 2026-12-26T18:27:06Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51989768687 2026-12-26T18:27:10Z branch=main - class RECURRING_BY_DESIGN
- `strategy-hub-db-publish.yml` run 51989800778 2026-12-26T18:27:26Z branch=main - class NEEDS_LOG
- `spike-scanner.yml` run 51989839092 2026-12-26T18:27:47Z branch=main - class RESTORED
- `picks-now-refresh.yml` run 51990274676 2026-12-26T18:31:22Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51990284052 2026-12-26T18:31:26Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51990293037 2026-12-26T18:31:30Z branch=main - class NEEDS_LOG
- `strategy-funnel-hourly.yml` run 51990443768 2026-12-26T18:32:44Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51990859059 2026-12-26T18:36:09Z branch=main - class NEEDS_LOG
- `goldmine-tracker.yml` run 51990928230 2026-12-26T18:36:43Z branch=main - class EXTERNAL
- `sports-clv-closing-capture.yml` run 51990954712 2026-12-26T18:36:57Z branch=main - class RECURRING_BY_DESIGN
- `backfill.yml` run 51991006060 2026-12-26T18:37:23Z branch=main - class DEFECT_OPEN
- `mega-mutation-tracker.yml` run 51991090896 2026-12-26T18:38:06Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51991348337 2026-12-26T18:40:17Z branch=main - class NEEDS_LOG
- `dashboard-pick-trader.yml` run 51991470138 2026-12-26T18:41:16Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51991889085 2026-12-26T18:44:50Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51992034969 2026-12-26T18:46:00Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51992069809 2026-12-26T18:46:18Z branch=main - class RECURRING_BY_DESIGN
- `quan-engine-live.yml` run 51992151109 2026-12-26T18:46:59Z branch=main - class NEEDS_LOG
- `outcome-resolver.yml` run 51992262700 2026-12-26T18:47:56Z branch=main - class NEEDS_LOG
- `claudes-test-portfolios.yml` run 51992538057 2026-12-26T18:50:15Z branch=main - class NEEDS_LOG
- `live-cache-header-guard.yml` run 51992576124 2026-12-26T18:50:33Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51992680134 2026-12-26T18:51:25Z branch=main - class LOW_IMPACT
- `gha-summary-report.yml` run 51992706051 2026-12-26T18:51:38Z branch=main - class FIXED_PR
- `deploy-riseoftheclaw.yml` run 51992961607 2026-12-26T18:53:47Z branch=main - class NEEDS_LOG
- `check-streamer-status.yml` run 51993003925 2026-12-26T18:54:08Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51993043277 2026-12-26T18:54:28Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51993254687 2026-12-26T18:56:15Z branch=main - class RECURRING_BY_DESIGN
- `tribunal-runtime-gate.yml` run 51993304676 2026-12-26T18:56:41Z branch=fix/outcome-resolver-load-error - class NEEDS_LOG
- `mysql-trading-sync.yml` run 51993522252 2026-12-26T18:58:36Z branch=main - class NEEDS_LOG
- `torontoevent-rapid-validation.yml` run 51993717571 2026-12-26T19:00:15Z branch=main - class WS_CLASS
- `deploy-battleground-ftp.yml` run 51994380608 2026-12-26T19:05:31Z branch=main - class NEEDS_LOG
- `qa-market-validation.yml` run 51994527079 2026-12-26T19:06:44Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51994723338 2026-12-26T19:08:20Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51994808583 2026-12-26T19:09:02Z branch=main - class RECURRING_BY_DESIGN
- `deploy-riseoftheclaw.yml` run 51994818199 2026-12-26T19:09:07Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51995023524 2026-12-26T19:10:46Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51995201917 2026-12-26T19:12:15Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51995468949 2026-12-26T19:14:33Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51995764458 2026-12-26T19:17:01Z branch=main - class NEEDS_LOG
- `low-score-tracker.yml` run 51996017588 2026-12-26T19:19:06Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- `gha-summary-report.yml` blob ABSENT on main

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
