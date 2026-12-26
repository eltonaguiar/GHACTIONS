# Executive summary - full workflow coverage (2026-12-26T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 25
- scheduled `alpha-engine-fast.yml` PENDING run 51908231671 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51895556342 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 51908425644 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 51908284415 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 51908188587 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51908139032 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51908192266 QUEUED
- scheduled `incubator-strategies.yml` PENDING run 51908494219 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51908300632 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51908418152 IN_PROGRESS
- scheduled `momentum-catcher.yml` PENDING run 51908576127 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 51907910569 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51907762492 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `signal-engine.yml` PENDING run 51908414712 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 51908228646 IN_PROGRESS
- scheduled `smart-picks-tracker.yml` PENDING run 51908502300 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51871433625 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `tv-paper-tpsl-watchdog.yml` PENDING run 51908580568 IN_PROGRESS
- scheduled `what-worked-insights.yml` CANCELLED run 51899220646 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 402 |
| RED | 7 |
| PENDING | 20 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **420 of 458** (green, or non-green with an established cause). Still needing a log read: **38**.

## Changes since the previous check

- new RED: 1 - db-backup-email.yml
- turned GREEN: 7 - ab_analysis.yml, alpha-engine-live.yml, copy-trader-intelligence.yml, holdout-power-refresh.yml, signal-integrator.yml, swarm-sync-v2.yml, torontoevent-spike-scanner.yml
- newly pending: 18

## Active scheduled workflows needing attention: 24 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `incubator-strategies.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `momentum-catcher.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| PENDING | `tv-paper-tpsl-watchdog.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `what-worked-insights.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51908231671
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51895556342
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51907953120
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51908425644
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=51908284415
- `deploy-battleground-ftp.yml` owner=unassigned latest=IN_PROGRESS run=51908439760
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=51908534570
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=51908188587
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51908139032
- `genome-daily-pipeline.yml` owner=unassigned latest=QUEUED run=51908192266
- `incubator-strategies.yml` owner=unassigned latest=IN_PROGRESS run=51908494219
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51908300632
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=51908418152
- `momentum-catcher.yml` owner=unassigned latest=IN_PROGRESS run=51908576127
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=51907910569
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51907762492
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-26T00:33:06Z `strategy-exploration.yml` run 51871433625
- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672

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
