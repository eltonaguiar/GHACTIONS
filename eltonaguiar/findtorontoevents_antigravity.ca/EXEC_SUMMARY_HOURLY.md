# Executive summary - full workflow coverage (2026-12-26T12:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 331; of those not green: 19
- scheduled `alpha-engine-fast.yml` PENDING run 51946282747 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51946615222 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 51946172674 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 51946508223 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51946168340 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51946257202 IN_PROGRESS
- scheduled `gha-queue-audit.yml` PENDING run 51946915167 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51946744799 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51946358559 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51946504141 PENDING
- scheduled `ml-feedback-loop.yml` PENDING run 51946994880 QUEUED
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `quan-engine-live.yml` PENDING run 51946757470 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` PENDING run 51946676636 IN_PROGRESS
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 411 |
| RED | 6 |
| PENDING | 13 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 458** (green, or non-green with an established cause). Still needing a log read: **28**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 6 - alpha-engine-live.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, gha-log-archive.yml, signal-integrator.yml, torontoevent-deploy-riseoftheclaw.yml
- newly pending: 12

## Active scheduled workflows needing attention: 18 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-queue-audit.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `ml-feedback-loop.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51946282747
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51946615222
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51946508223
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51946168340
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51946257202
- `gha-queue-audit.yml` owner=unassigned latest=IN_PROGRESS run=51946915167
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51946744799
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51946358559
- `meta-strategy.yml` owner=unassigned latest=PENDING run=51946504141
- `ml-feedback-loop.yml` owner=unassigned latest=QUEUED run=51946994880
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51946757470
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51914259278
- `strategy-exploration.yml` owner=unassigned latest=IN_PROGRESS run=51946676636
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018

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
