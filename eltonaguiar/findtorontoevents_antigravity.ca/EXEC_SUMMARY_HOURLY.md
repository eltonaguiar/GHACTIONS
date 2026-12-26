# Executive summary - full workflow coverage (2026-12-26T22:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 27
- scheduled `actions-failure-guardian.yml` PENDING run 52017415854 IN_PROGRESS
- scheduled `alpha-engine-fast.yml` PENDING run 52016077609 IN_PROGRESS
- scheduled `alpha-engine-live.yml` PENDING run 52003963379 IN_PROGRESS
- scheduled `audit-hourly-update.yml` PENDING run 52017535473 IN_PROGRESS
- scheduled `audit3-ledger.yml` RED run 51989761037 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51987438303 FAILURE
- scheduled `crypto-winner-scan.yml` RED run 51987947020 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` PENDING run 52016687319 IN_PROGRESS
- scheduled `forward-observations-ingest.yml` CANCELLED run 51991702211 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 52015948611 IN_PROGRESS
- scheduled `goldmine-tracker.yml` RED run 51990928230 FAILURE
- scheduled `hoffman-tracker.yml` RED run 51988495153 FAILURE
- scheduled `live-cache-header-guard.yml` RED run 51992576124 FAILURE
- scheduled `live_spike_trading.yml` PENDING run 52016189278 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52016257616 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-live-pnl.yml` PENDING run 52017536305 IN_PROGRESS
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52015754520 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 52017459452 IN_PROGRESS
- scheduled `winner-pattern-scanner.yml` PENDING run 52017601979 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 402 |
| RED | 14 |
| PENDING | 13 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **423 of 458** (green, or non-green with an established cause). Still needing a log read: **35**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 20 - audit-dashboard.yml, backfill.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, daily-feed-summary.yml, daily-top-picks-filter.yml, dashboard-pick-trader.yml, feed-health.yml
- newly pending: 9

## Active scheduled workflows needing attention: 26 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit3-ledger.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `goldmine-tracker.yml` | EXTERNAL | none |
| RED | `hoffman-tracker.yml` | NEEDS_LOG | - |
| RED | `live-cache-header-guard.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-refresh.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-hourly-update.yml` | NEEDS_LOG | - |
| PENDING | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| PENDING | `winner-pattern-scanner.yml` | NEEDS_LOG | - |
| CANCELLED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=IN_PROGRESS run=52017415854
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52016077609
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52003963379
- `audit-hourly-update.yml` owner=unassigned latest=IN_PROGRESS run=52017535473
- `audit3-ledger.yml` owner=unassigned latest=FAILURE run=51989761037
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51987947020
- `db-sync-tmp-reaper.yml` owner=unassigned latest=IN_PROGRESS run=52016687319
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `forward-observations-ingest.yml` owner=unassigned latest=CANCELLED run=51991702211
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52015948611
- `hoffman-tracker.yml` owner=unassigned latest=FAILURE run=51988495153
- `live-cache-header-guard.yml` owner=unassigned latest=FAILURE run=51992576124
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52016189278
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52016257616
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `picks-now-live-pnl.yml` owner=unassigned latest=IN_PROGRESS run=52017536305
- `picks-now-refresh.yml` owner=unassigned latest=FAILURE run=51990274676
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52015754520
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51914259278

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

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- none

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
