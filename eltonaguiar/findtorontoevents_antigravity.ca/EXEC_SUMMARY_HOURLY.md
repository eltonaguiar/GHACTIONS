# Executive summary - full workflow coverage (2026-12-26T23:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 22
- scheduled `alpha-engine-live.yml` PENDING run 52017898964 IN_PROGRESS
- scheduled `audit3-ledger.yml` RED run 51989761037 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 52024136577 IN_PROGRESS
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51987438303 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52021388198 IN_PROGRESS
- scheduled `crypto-winner-scan.yml` RED run 51987947020 FAILURE
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `forward-observations-ingest.yml` CANCELLED run 51991702211 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 52022751031 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52024143072 IN_PROGRESS
- scheduled `goldmine-tracker.yml` RED run 51990928230 FAILURE
- scheduled `hoffman-tracker.yml` RED run 51988495153 FAILURE
- scheduled `live-cache-header-guard.yml` RED run 51992576124 FAILURE
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52024140641 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51946676636 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 52024233383 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 408 |
| RED | 14 |
| PENDING | 7 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 458** (green, or non-green with an established cause). Still needing a log read: **28**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 10 - actions-failure-guardian.yml, alpha-engine-fast.yml, audit-hourly-update.yml, db-sync-tmp-reaper.yml, live_spike_trading.yml, meta-strategy.yml, picks-now-live-pnl.yml, qa-market-validation.yml
- newly pending: 4

## Active scheduled workflows needing attention: 22 (sports excluded)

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
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52017898964
- `audit3-ledger.yml` owner=unassigned latest=FAILURE run=51989761037
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52024136577
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52021388198
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51987947020
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `forward-observations-ingest.yml` owner=unassigned latest=CANCELLED run=51991702211
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52022751031
- `hoffman-tracker.yml` owner=unassigned latest=FAILURE run=51988495153
- `live-cache-header-guard.yml` owner=unassigned latest=FAILURE run=51992576124
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `picks-now-refresh.yml` owner=unassigned latest=FAILURE run=51990274676
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51914259278
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52024140641
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=51946676636
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None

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

- `deploy-riseoftheclaw.yml` run 52021040222 2026-12-26T22:53:46Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
