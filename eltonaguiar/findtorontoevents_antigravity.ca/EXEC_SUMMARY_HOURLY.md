# Executive summary - full workflow coverage (2026-12-27T01:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 18
- scheduled `alpha-engine-live.yml` PENDING run 52033194174 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52032308267 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52034738100 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `dynamic-alpha-engine.yml` PENDING run 52033258499 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52036317637 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52037387170 QUEUED
- scheduled `multi-asset-scanner.yml` PENDING run 52036832761 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52037363214 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` RED run 52032346754 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-rapid-validation.yml` RED run 52035044346 FAILURE
- scheduled `torontoevent-spike-scanner.yml` RED run 52035726146 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 412 |
| RED | 10 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **433 of 458** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 2 - torontoevent-rapid-validation.yml, torontoevent-spike-scanner.yml
- turned GREEN: 9 - audit3-ledger.yml, clean-ledger-v2-rebuild.yml, crypto-winner-scan.yml, forward-observations-ingest.yml, goldmine-tracker.yml, hoffman-tracker.yml, live-cache-header-guard.yml, live_trading.yml
- newly pending: 8

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-refresh.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-alpha-engine.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52033194174
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52032308267
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52034738100
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `dynamic-alpha-engine.yml` owner=unassigned latest=IN_PROGRESS run=52033258499
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52036317637
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52036832761
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `picks-now-refresh.yml` owner=unassigned latest=FAILURE run=51990274676
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51914259278
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52037363214
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=52032346754
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T18:31:22Z `picks-now-refresh.yml` run 51990274676
- 2026-12-27T00:35:30Z `strategy-exploration.yml` run 52032346754
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750
- 2026-12-27T01:00:11Z `torontoevent-rapid-validation.yml` run 52035044346
- 2026-12-27T01:06:14Z `torontoevent-spike-scanner.yml` run 52035726146

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `strategy-exploration.yml` run 52032346754 2026-12-27T00:35:30Z branch=main - class NEEDS_LOG
- `statistical_validation.yml` run 52033214750 2026-12-27T00:43:26Z branch=main - class REAL_DATA_GUARD
- `torontoevent-rapid-validation.yml` run 52035044346 2026-12-27T01:00:11Z branch=main - class WS_CLASS

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
