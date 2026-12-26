# Executive summary - full workflow coverage (2026-12-26T21:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 41
- scheduled `actions-failure-guardian.yml` RED run 52006907320 FAILURE
- scheduled `alpha-engine-live.yml` PENDING run 52003963379 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 52002527692 FAILURE
- scheduled `audit3-ledger.yml` RED run 51989761037 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `backfill.yml` RED run 52005290962 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 52010402114 IN_PROGRESS
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51987438303 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52007520662 IN_PROGRESS
- scheduled `crypto-winner-scan.yml` RED run 51987947020 FAILURE
- scheduled `daily-feed-summary.yml` RED run 52002008209 FAILURE
- scheduled `daily-top-picks-filter.yml` RED run 52003617257 FAILURE
- scheduled `dashboard-pick-trader.yml` RED run 52005748549 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `feed-health.yml` RED run 52005563900 FAILURE
- scheduled `forward-observations-ingest.yml` CANCELLED run 51991702211 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 52008956111 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52010429999 IN_PROGRESS
- scheduled `ghcopilot-paper-monitor.yml` RED run 52003764235 FAILURE
- scheduled `goldmine-tracker.yml` RED run 51990928230 FAILURE
- scheduled `hoffman-tracker.yml` RED run 51988495153 FAILURE
- scheduled `live-cache-header-guard.yml` RED run 51992576124 FAILURE
- scheduled `live-monitor-refresh.yml` RED run 52006276670 FAILURE
- scheduled `mega-mutation-tracker.yml` RED run 52005454577 FAILURE
- scheduled `ml-gatekeeper-train-ab.yml` RED run 51998785755 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-live-pnl.yml` RED run 52003633845 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52008758541 IN_PROGRESS
- scheduled `rapid-validation-CLAUDECODE_Feb152026.yml` RED run 52003650431 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52010407743 IN_PROGRESS
- scheduled `spike-scanner.yml` RED run 52004111641 FAILURE
- scheduled `sports-clv-closing-capture.yml` PENDING run 52010347744 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `strategy-funnel-hourly.yml` RED run 52004717893 FAILURE
- scheduled `strategy-health-monitor.yml` RED run 52005257723 FAILURE
- scheduled `strategy-hub-db-publish.yml` RED run 52004128345 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 52010538405 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 389 |
| RED | 31 |
| PENDING | 9 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **414 of 458** (green, or non-green with an established cause). Still needing a log read: **44**.

## Changes since the previous check

- new RED: 2 - audit-dashboard.yml, strategy-health-monitor.yml
- turned GREEN: 21 - alpha-engine-fast.yml, analyst-tracker.yml, asterdex-paper-trading.yml, check-streamer-status.yml, ci-tests.yml, cross-aggregator.yml, crypto-ohlcv-refresh.yml, db-sync-tmp-reaper.yml
- newly pending: 6

## Active scheduled workflows needing attention: 39 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `audit3-ledger.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `daily-feed-summary.yml` | NEEDS_LOG | - |
| RED | `daily-top-picks-filter.yml` | NEEDS_LOG | - |
| RED | `dashboard-pick-trader.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `feed-health.yml` | NEEDS_LOG | - |
| RED | `ghcopilot-paper-monitor.yml` | NEEDS_LOG | - |
| RED | `goldmine-tracker.yml` | EXTERNAL | none |
| RED | `hoffman-tracker.yml` | NEEDS_LOG | - |
| RED | `live-cache-header-guard.yml` | NEEDS_LOG | - |
| RED | `live-monitor-refresh.yml` | NEEDS_LOG | - |
| RED | `mega-mutation-tracker.yml` | NEEDS_LOG | - |
| RED | `ml-gatekeeper-train-ab.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| RED | `picks-now-refresh.yml` | NEEDS_LOG | - |
| RED | `rapid-validation-CLAUDECODE_Feb152026.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `strategy-funnel-hourly.yml` | NEEDS_LOG | - |
| RED | `strategy-health-monitor.yml` | NEEDS_LOG | - |
| RED | `strategy-hub-db-publish.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `spike-scanner.yml`, `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=FAILURE run=52006907320
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52003963379
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=52002527692
- `audit3-ledger.yml` owner=unassigned latest=FAILURE run=51989761037
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52010402114
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52007520662
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51987947020
- `daily-feed-summary.yml` owner=unassigned latest=FAILURE run=52002008209
- `daily-top-picks-filter.yml` owner=unassigned latest=FAILURE run=52003617257
- `dashboard-pick-trader.yml` owner=unassigned latest=FAILURE run=52005748549
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `feed-health.yml` owner=unassigned latest=FAILURE run=52005563900
- `forward-observations-ingest.yml` owner=unassigned latest=CANCELLED run=51991702211
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52008956111
- `ghcopilot-paper-monitor.yml` owner=unassigned latest=FAILURE run=52003764235
- `hoffman-tracker.yml` owner=unassigned latest=FAILURE run=51988495153
- `live-cache-header-guard.yml` owner=unassigned latest=FAILURE run=51992576124
- `live-monitor-refresh.yml` owner=unassigned latest=FAILURE run=52006276670
- `mega-mutation-tracker.yml` owner=unassigned latest=FAILURE run=52005454577
- `ml-gatekeeper-train-ab.yml` owner=unassigned latest=FAILURE run=51998785755
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T12:18:53Z `strategy-exploration.yml` run 51946676636
- 2026-12-26T18:08:19Z `clean-ledger-v2-rebuild.yml` run 51987438303
- 2026-12-26T18:12:27Z `crypto-winner-scan.yml` run 51987947020
- 2026-12-26T18:16:50Z `hoffman-tracker.yml` run 51988495153
- 2026-12-26T18:27:06Z `audit3-ledger.yml` run 51989761037
- 2026-12-26T18:31:22Z `picks-now-refresh.yml` run 51990274676
- 2026-12-26T18:36:43Z `goldmine-tracker.yml` run 51990928230
- 2026-12-26T18:50:33Z `live-cache-header-guard.yml` run 51992576124
- 2026-12-26T19:42:13Z `ml-gatekeeper-train-ab.yml` run 51998785755
- 2026-12-26T20:09:47Z `daily-feed-summary.yml` run 52002008209
- 2026-12-26T20:14:02Z `audit-dashboard.yml` run 52002527692
- 2026-12-26T20:23:04Z `daily-top-picks-filter.yml` run 52003617257
- 2026-12-26T20:23:12Z `picks-now-live-pnl.yml` run 52003633845
- 2026-12-26T20:23:20Z `rapid-validation-CLAUDECODE_Feb152026.yml` run 52003650431
- 2026-12-26T20:24:18Z `ghcopilot-paper-monitor.yml` run 52003764235
- 2026-12-26T20:27:18Z `spike-scanner.yml` run 52004111641
- 2026-12-26T20:27:27Z `strategy-hub-db-publish.yml` run 52004128345
- 2026-12-26T20:32:25Z `strategy-funnel-hourly.yml` run 52004717893
- 2026-12-26T20:36:58Z `strategy-health-monitor.yml` run 52005257723
- 2026-12-26T20:37:15Z `backfill.yml` run 52005290962
- 2026-12-26T20:38:42Z `mega-mutation-tracker.yml` run 52005454577
- 2026-12-26T20:39:41Z `feed-health.yml` run 52005563900
- 2026-12-26T20:41:14Z `dashboard-pick-trader.yml` run 52005748549
- 2026-12-26T20:45:47Z `live-monitor-refresh.yml` run 52006276670
- 2026-12-26T20:51:14Z `actions-failure-guardian.yml` run 52006907320

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `claudes-test-portfolios.yml` run 52003431138 2026-12-26T20:21:31Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 52003446759 2026-12-26T20:21:39Z branch=main - class RECURRING_BY_DESIGN
- `torontoevent-deploy-riseoftheclaw.yml` run 52003561870 2026-12-26T20:22:37Z branch=main - class LOW_IMPACT
- `daily-top-picks-filter.yml` run 52003617257 2026-12-26T20:23:04Z branch=main - class NEEDS_LOG
- `picks-now-live-pnl.yml` run 52003633845 2026-12-26T20:23:12Z branch=main - class NEEDS_LOG
- `rapid-validation-CLAUDECODE_Feb152026.yml` run 52003650431 2026-12-26T20:23:20Z branch=main - class NEEDS_LOG
- `ghcopilot-paper-monitor.yml` run 52003764235 2026-12-26T20:24:18Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 52003780277 2026-12-26T20:24:26Z branch=main - class NEEDS_LOG
- `spike-scanner.yml` run 52004111641 2026-12-26T20:27:18Z branch=main - class RESTORED
- `strategy-hub-db-publish.yml` run 52004128345 2026-12-26T20:27:27Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 52004511699 2026-12-26T20:30:44Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 52004586675 2026-12-26T20:31:19Z branch=main - class RECURRING_BY_DESIGN
- `strategy-funnel-hourly.yml` run 52004717893 2026-12-26T20:32:25Z branch=main - class NEEDS_LOG
- `torontoevent-spike-scanner.yml` run 52004841934 2026-12-26T20:33:28Z branch=main - class RESTORED
- `db-sync-tmp-reaper.yml` run 52005127942 2026-12-26T20:35:50Z branch=main - class NEEDS_LOG
- `strategy-health-monitor.yml` run 52005257723 2026-12-26T20:36:58Z branch=main - class NEEDS_LOG
- `backfill.yml` run 52005290962 2026-12-26T20:37:15Z branch=main - class DEFECT_OPEN
- `mega-mutation-tracker.yml` run 52005454577 2026-12-26T20:38:42Z branch=main - class NEEDS_LOG
- `feed-health.yml` run 52005563900 2026-12-26T20:39:41Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 52005602372 2026-12-26T20:40:02Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 52005740894 2026-12-26T20:41:10Z branch=main - class RECURRING_BY_DESIGN
- `dashboard-pick-trader.yml` run 52005748549 2026-12-26T20:41:14Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 52006276670 2026-12-26T20:45:47Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 52006380469 2026-12-26T20:46:41Z branch=main - class NEEDS_LOG
- `actions-failure-guardian.yml` run 52006907320 2026-12-26T20:51:14Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
