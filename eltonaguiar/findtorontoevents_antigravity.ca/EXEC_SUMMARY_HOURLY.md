# Executive summary - full workflow coverage (2026-12-24T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 327; of those not green: 24
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51525649837 IN_PROGRESS
- scheduled `analyst-tracker.yml` CANCELLED run 51507863539 CANCELLED
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `ci-tests.yml` RED run 51508424280 FAILURE
- scheduled `cross-db-audit.yml` PENDING run 51525686604 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 51525705701 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `deploy-riseoftheclaw.yml` PENDING run 51525619274 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51525483444 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51525595778 IN_PROGRESS
- scheduled `hub-sync.yml` PENDING run 51525676519 IN_PROGRESS
- scheduled `kimi-goldmine-collector.yml` PENDING run 51525814929 QUEUED
- scheduled `live_spike_trading.yml` PENDING run 51525753212 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 51525599703 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51525060979 IN_PROGRESS
- scheduled `proven-strategies-scanner.yml` CANCELLED run 51512921545 CANCELLED
- scheduled `qa-market-validation.yml` PENDING run 51524832349 IN_PROGRESS
- scheduled `quick-guess-ml.yml` PENDING run 51525547815 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 51525687178 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 51525644116 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` PENDING run 51524129865 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 399 |
| RED | 4 |
| PENDING | 16 |
| SKIPPED | 1 |
| CANCELLED | 7 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **418 of 443** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 5 - ab_analysis.yml, alpha-engine-live.yml, hindsight-learner.yml, signal-integrator.yml, torontoevent-goldmine-tracker.yml
- newly pending: 14

## Active scheduled workflows needing attention: 22 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `cross-db-audit.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `kimi-goldmine-collector.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quick-guess-ml.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| CANCELLED | `analyst-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `proven-strategies-scanner.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51525649837
- `analyst-tracker.yml` owner=unassigned latest=CANCELLED run=51507863539
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51508424280
- `cross-db-audit.yml` owner=unassigned latest=IN_PROGRESS run=51525686604
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=51525705701
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=51525619274
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51525483444
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51525595778
- `hub-sync.yml` owner=unassigned latest=IN_PROGRESS run=51525676519
- `kimi-goldmine-collector.yml` owner=unassigned latest=QUEUED run=51525814929
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51525753212
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51525599703
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=51525060979
- `proven-strategies-scanner.yml` owner=unassigned latest=CANCELLED run=51512921545
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51524832349
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `quick-guess-ml.yml` owner=unassigned latest=IN_PROGRESS run=51525547815
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=51525687178
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=51525644116
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T04:22:10Z `ci-tests.yml` run 51508424280

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-goldmine-tracker.yml` run 51517631386 2026-12-24T05:26:08Z branch=fix/goldmine-non-json-retry - class NEEDS_LOG
- `ci-tests.yml` run 51517630692 2026-12-24T05:26:08Z branch=fix/goldmine-non-json-retry - class NEEDS_LOG
- `ci-tests.yml` run 51517874572 2026-12-24T05:27:52Z branch=fix/goldmine-non-json-retry - class NEEDS_LOG
- `deploy-riseoftheclaw.yml` run 51523373416 2026-12-24T06:05:36Z branch=fix/pages-deploy-twirp-index-backoff - class NEEDS_LOG
- `ci-tests.yml` run 51523373374 2026-12-24T06:05:36Z branch=fix/pages-deploy-twirp-index-backoff - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
