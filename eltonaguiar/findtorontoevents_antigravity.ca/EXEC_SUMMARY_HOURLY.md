# Executive summary - full workflow coverage (2026-12-26T15:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 30
- scheduled `alpha-engine-live.yml` RED run 51960949372 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `backfill.yml` RED run 51962307420 FAILURE
- scheduled `check-streamer-status.yml` RED run 51964148273 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 51967397634 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 51964485121 IN_PROGRESS
- scheduled `dashboard-pick-trader.yml` RED run 51962694693 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` RED run 51966679197 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51965551823 FAILURE
- scheduled `deploy-riseoftheclaw.yml` RED run 51966031803 FAILURE
- scheduled `feed-health.yml` RED run 51962489365 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51965952542 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` RED run 51966011595 FAILURE
- scheduled `gha-log-archive.yml` PENDING run 51967424309 IN_PROGRESS
- scheduled `live-monitor-refresh.yml` RED run 51963232911 FAILURE
- scheduled `low-score-tracker.yml` RED run 51967113592 FAILURE
- scheduled `meme-scanner-v2.yml` RED run 51966233256 FAILURE
- scheduled `mysql-trading-sync.yml` RED run 51964629019 FAILURE
- scheduled `outcome-resolver.yml` RED run 51963475452 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `quan-engine-live.yml` RED run 51966834834 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51967364069 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` RED run 51967331152 FAILURE
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `strategy-hub-db-publish.yml` RED run 51961070379 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51967484766 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 397 |
| RED | 25 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **420 of 458** (green, or non-green with an established cause). Still needing a log read: **38**.

## Changes since the previous check

- new RED: 18 - alpha-engine-live.yml, backfill.yml, check-streamer-status.yml, dashboard-pick-trader.yml, db-sync-tmp-reaper.yml, deploy-battleground-ftp.yml, deploy-findcryptopairs-ftp.yml, deploy-riseoftheclaw.yml
- turned GREEN: 3 - alpha-engine-fast.yml, live_spike_trading.yml, master-automation-scheduler.yml
- newly pending: 3

## Active scheduled workflows needing attention: 29 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-live.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `dashboard-pick-trader.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| RED | `feed-health.yml` | NEEDS_LOG | - |
| RED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| RED | `live-monitor-refresh.yml` | NEEDS_LOG | - |
| RED | `low-score-tracker.yml` | NEEDS_LOG | - |
| RED | `meme-scanner-v2.yml` | NEEDS_LOG | - |
| RED | `mysql-trading-sync.yml` | NEEDS_LOG | - |
| RED | `outcome-resolver.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `quan-engine-live.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `strategy-hub-db-publish.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=FAILURE run=51960949372
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51964148273
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51966182418
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51967397634
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51964485121
- `dashboard-pick-trader.yml` owner=unassigned latest=FAILURE run=51962694693
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=51966679197
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51965551823
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51966454597
- `deploy-riseoftheclaw.yml` owner=unassigned latest=FAILURE run=51966031803
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `feed-health.yml` owner=unassigned latest=FAILURE run=51962489365
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51965952542
- `genome-daily-pipeline.yml` owner=unassigned latest=FAILURE run=51966011595
- `live-monitor-refresh.yml` owner=unassigned latest=FAILURE run=51963232911
- `low-score-tracker.yml` owner=unassigned latest=FAILURE run=51967113592
- `meme-scanner-v2.yml` owner=unassigned latest=FAILURE run=51966233256
- `mysql-trading-sync.yml` owner=unassigned latest=FAILURE run=51964629019
- `outcome-resolver.yml` owner=unassigned latest=FAILURE run=51963475452
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `quan-engine-live.yml` owner=unassigned latest=FAILURE run=51966834834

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
- 2026-12-26T14:26:55Z `strategy-hub-db-publish.yml` run 51961070379
- 2026-12-26T14:37:40Z `backfill.yml` run 51962307420
- 2026-12-26T14:39:19Z `feed-health.yml` run 51962489365
- 2026-12-26T14:41:06Z `dashboard-pick-trader.yml` run 51962694693
- 2026-12-26T14:45:49Z `live-monitor-refresh.yml` run 51963232911
- 2026-12-26T14:47:59Z `outcome-resolver.yml` run 51963475452
- 2026-12-26T14:53:53Z `check-streamer-status.yml` run 51964148273
- 2026-12-26T14:58:10Z `mysql-trading-sync.yml` run 51964629019
- 2026-12-26T15:05:53Z `deploy-battleground-ftp.yml` run 51965551823
- 2026-12-26T15:09:46Z `genome-daily-pipeline.yml` run 51966011595
- 2026-12-26T15:09:56Z `deploy-riseoftheclaw.yml` run 51966031803
- 2026-12-26T15:11:30Z `meme-scanner-v2.yml` run 51966233256
- 2026-12-26T15:13:23Z `deploy-findcryptopairs-ftp.yml` run 51966454597
- 2026-12-26T15:15:19Z `db-sync-tmp-reaper.yml` run 51966679197
- 2026-12-26T15:16:36Z `quan-engine-live.yml` run 51966834834
- 2026-12-26T15:18:57Z `low-score-tracker.yml` run 51967113592
- 2026-12-26T15:20:43Z `sports-clv-closing-capture.yml` run 51967331152

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-deploy-riseoftheclaw.yml` run 51960527393 2026-12-26T14:22:10Z branch=main - class LOW_IMPACT
- `alpha-engine-live.yml` run 51960949372 2026-12-26T14:25:51Z branch=main - class NEEDS_LOG
- `strategy-hub-db-publish.yml` run 51961070379 2026-12-26T14:26:55Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51961393205 2026-12-26T14:29:55Z branch=main - class RECURRING_BY_DESIGN
- `meme-scanner-v2.yml` run 51961513902 2026-12-26T14:30:51Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51961635805 2026-12-26T14:31:51Z branch=main - class NEEDS_LOG
- `backfill.yml` run 51962307420 2026-12-26T14:37:40Z branch=main - class DEFECT_OPEN
- `feed-health.yml` run 51962489365 2026-12-26T14:39:19Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51962512327 2026-12-26T14:39:32Z branch=main - class RECURRING_BY_DESIGN
- `deploy-findcryptopairs-ftp.yml` run 51962642830 2026-12-26T14:40:39Z branch=main - class NEEDS_LOG
- `dashboard-pick-trader.yml` run 51962694693 2026-12-26T14:41:06Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51963089703 2026-12-26T14:44:36Z branch=main - class NEEDS_LOG
- `live-monitor-refresh.yml` run 51963232911 2026-12-26T14:45:49Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51963346741 2026-12-26T14:46:50Z branch=main - class NEEDS_LOG
- `outcome-resolver.yml` run 51963475452 2026-12-26T14:47:59Z branch=main - class NEEDS_LOG
- `claudes-test-portfolios.yml` run 51963708382 2026-12-26T14:50:03Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51963846174 2026-12-26T14:51:12Z branch=main - class LOW_IMPACT
- `deploy-riseoftheclaw.yml` run 51964122171 2026-12-26T14:53:39Z branch=main - class NEEDS_LOG
- `check-streamer-status.yml` run 51964148273 2026-12-26T14:53:53Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51964199277 2026-12-26T14:54:20Z branch=main - class NEEDS_LOG
- `mysql-trading-sync.yml` run 51964629019 2026-12-26T14:58:10Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51964654200 2026-12-26T14:58:23Z branch=main - class RECURRING_BY_DESIGN
- `deploy-battleground-ftp.yml` run 51965551823 2026-12-26T15:05:53Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51965923084 2026-12-26T15:09:01Z branch=main - class NEEDS_LOG
- `genome-daily-pipeline.yml` run 51966011595 2026-12-26T15:09:46Z branch=main - class NEEDS_LOG
- `deploy-riseoftheclaw.yml` run 51966031803 2026-12-26T15:09:56Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51966094353 2026-12-26T15:10:24Z branch=main - class RECURRING_BY_DESIGN
- `meme-scanner-v2.yml` run 51966233256 2026-12-26T15:11:30Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51966454597 2026-12-26T15:13:23Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51966679197 2026-12-26T15:15:19Z branch=main - class NEEDS_LOG
- `quan-engine-live.yml` run 51966834834 2026-12-26T15:16:36Z branch=main - class NEEDS_LOG
- `low-score-tracker.yml` run 51967113592 2026-12-26T15:18:57Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
