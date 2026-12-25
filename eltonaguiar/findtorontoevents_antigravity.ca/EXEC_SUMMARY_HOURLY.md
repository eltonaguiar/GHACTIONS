# Executive summary - full workflow coverage (2026-12-25T08:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 16
- scheduled `alpha-engine-fast.yml` PENDING run 51753692350 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51754192338 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51754092815 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 51753952061 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `db-sync-to-mirror.yml` RED run 51744465525 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51753522650 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51754260976 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51753799994 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51754132272 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51754266369 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 51754241878 IN_PROGRESS
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 411 |
| RED | 7 |
| PENDING | 11 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 457** (green, or non-green with an established cause). Still needing a log read: **27**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 5 - alpha-engine-live.yml, copy-trader-intelligence.yml, guard-bare-git-add.yml, outcome-resolver.yml, torontoevent-goldmine-tracker.yml
- newly pending: 9

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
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
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51753692350
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51754192338
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51754092815
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51753509882
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51753952061
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51753522650
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51754260976
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51753799994
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51754132272
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51754266369
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545
- `self_optimizing_trading.yml` owner=unassigned latest=IN_PROGRESS run=51754241878
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T06:39:26Z `statistical_validation.yml` run 51741132142
- 2026-12-25T07:05:10Z `db-sync-to-mirror.yml` run 51744465525
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `actions-failure-guardian.yml` run 51746897368 2026-12-25T07:23:34Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51747389294 2026-12-25T07:27:18Z branch=main - class NEEDS_LOG
- `auto-shutdown-monitor.yml` run 51753875730 2026-12-25T08:17:07Z branch=main - class GUARD_OK

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
