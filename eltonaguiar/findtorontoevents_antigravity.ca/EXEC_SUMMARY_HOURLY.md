# Executive summary - full workflow coverage (2026-12-29T12:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 35
- scheduled `2hour_challenge.yml` PENDING run 52518810225 IN_PROGRESS
- scheduled `alpha-engine-fast.yml` PENDING run 52518747694 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 52519278420 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52519390314 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52519310361 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 52518580536 IN_PROGRESS
- scheduled `continuous-improvement-monitor.yml` PENDING run 52519177289 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52519075137 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 52518830383 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52518719602 IN_PROGRESS
- scheduled `dynamic-universe.yml` PENDING run 52519337344 IN_PROGRESS
- scheduled `fred-macro-refresh.yml` RED run 52469362883 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52518566798 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52518696958 IN_PROGRESS
- scheduled `gha-quality-framework.yml` PENDING run 52519348007 IN_PROGRESS
- scheduled `hoffman-tracker.yml` PENDING run 52519485910 QUEUED
- scheduled `live_spike_trading.yml` PENDING run 52518890117 IN_PROGRESS
- scheduled `live_trading_canada.yml` PENDING run 52519308557 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52519366893 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52519072512 PENDING
- scheduled `ml-feedback-retrain.yml` PENDING run 52519361441 IN_PROGRESS
- scheduled `momentum-catcher.yml` PENDING run 52519309332 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52519404525 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `penny-stock-picks.yml` PENDING run 52519070162 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 52519376497 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52519539050 QUEUED
- scheduled `realtime-challenge.yml` PENDING run 52519419012 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 52519486004 IN_PROGRESS
- scheduled `signal-engine.yml` PENDING run 52519059504 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52519385082 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `strategy-exploration.yml` PENDING run 52519349007 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 395 |
| RED | 6 |
| PENDING | 31 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **414 of 460** (green, or non-green with an established cause). Still needing a log read: **46**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 6 - alpha-engine-live.yml, claudes-test-portfolios.yml, gha-log-archive.yml, polymarket-signals.yml, signal-integrator.yml, torontoevent-spike-scanner.yml
- newly pending: 29

## Active scheduled workflows needing attention: 34 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `fred-macro-refresh.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `2hour_challenge.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| PENDING | `hoffman-tracker.yml` | NEEDS_LOG | - |
| PENDING | `live_trading_canada.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `ml-feedback-retrain.yml` | NEEDS_LOG | - |
| PENDING | `momentum-catcher.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `penny-stock-picks.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `realtime-challenge.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=52518810225
- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52518747694
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52519278420
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52519390314
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52519310361
- `ci-tests.yml` owner=unassigned latest=CANCELLED run=52493022907
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52519177289
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52519075137
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=52518830383
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=52519316866
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52518719602
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=52519337344
- `fred-macro-refresh.yml` owner=unassigned latest=FAILURE run=52469362883
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52518566798
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52518696958
- `hoffman-tracker.yml` owner=unassigned latest=QUEUED run=52519485910
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52518890117
- `live_trading_canada.yml` owner=unassigned latest=IN_PROGRESS run=52519308557
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52519366893
- `meta-strategy.yml` owner=unassigned latest=PENDING run=52519072512

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631
- 2026-12-29T07:02:45Z `fred-macro-refresh.yml` run 52469362883
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408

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
