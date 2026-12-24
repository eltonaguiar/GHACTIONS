# Executive summary - full workflow coverage (2026-12-24T12:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 322; of those not green: 38
- scheduled `2hour_challenge.yml` PENDING run 51583326738 IN_PROGRESS
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51583220231 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 51583705907 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51583851400 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51583715963 IN_PROGRESS
- scheduled `claude-gainer-tracker.yml` PENDING run 51583058806 IN_PROGRESS
- scheduled `continuous-improvement-monitor.yml` PENDING run 51583595974 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 51583562295 IN_PROGRESS
- scheduled `crypto-winner-scan.yml` RED run 51583115129 FAILURE
- scheduled `data-pipeline-test.yml` PENDING run 51583319239 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 51583157139 IN_PROGRESS
- scheduled `dynamic-universe.yml` PENDING run 51583805970 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51583059248 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51583141411 IN_PROGRESS
- scheduled `gha-quality-framework.yml` PENDING run 51583823214 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51583908392 IN_PROGRESS
- scheduled `hoffman-tracker.yml` PENDING run 51583910025 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51583343148 IN_PROGRESS
- scheduled `live_trading_canada.yml` PENDING run 51583840869 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51583865774 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51583568442 PENDING
- scheduled `ml-feedback-retrain.yml` PENDING run 51583851320 IN_PROGRESS
- scheduled `momentum-catcher.yml` PENDING run 51583800628 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 51583862749 IN_PROGRESS
- scheduled `penny-stock-picks.yml` PENDING run 51583566545 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51582742591 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51583863355 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51582515166 IN_PROGRESS
- scheduled `realtime-challenge.yml` PENDING run 51583870063 IN_PROGRESS
- scheduled `self_optimizing_trading.yml` PENDING run 51583905758 IN_PROGRESS
- scheduled `sidecar-status-update.yml` PENDING run 51583164128 IN_PROGRESS
- scheduled `signal-engine.yml` PENDING run 51583516939 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 51583863685 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 51583230117 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `strategy-exploration.yml` PENDING run 51583835560 IN_PROGRESS
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 381 |
| RED | 4 |
| PENDING | 37 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **401 of 443** (green, or non-green with an established cause). Still needing a log read: **42**.

## Changes since the previous check

- new RED: 1 - crypto-winner-scan.yml
- turned GREEN: 4 - alpha-engine-live.yml, copy-trader-intelligence.yml, gha-log-archive.yml, signal-integrator.yml
- newly pending: 34

## Active scheduled workflows needing attention: 37 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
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
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `hoffman-tracker.yml` | NEEDS_LOG | - |
| PENDING | `live_trading_canada.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `ml-feedback-retrain.yml` | NEEDS_LOG | - |
| PENDING | `momentum-catcher.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `penny-stock-picks.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `realtime-challenge.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `sidecar-status-update.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=51583326738
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51583220231
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=51583705907
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51583851400
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51583715963
- `ci-tests.yml` owner=unassigned latest=PENDING run=51583235607
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=51583595974
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51583562295
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51583115129
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=51583319239
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=51583866396
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=51583157139
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=51583805970
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51583059248
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51583141411
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51583908392
- `hoffman-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51583910025
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51583343148
- `live_trading_canada.yml` owner=unassigned latest=IN_PROGRESS run=51583840869
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51583865774
- `meta-strategy.yml` owner=unassigned latest=PENDING run=51583568442

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T10:47:01Z `auto-shutdown-monitor.yml` run 51568755494
- 2026-12-24T12:16:29Z `crypto-winner-scan.yml` run 51583115129

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-to-mirror.yml` run 51578287291 2026-12-24T11:46:08Z branch=main - class WS_CLASS
- `deploy-health-watchdog.yml` run 51579197749 2026-12-24T11:51:58Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51582042509 2026-12-24T12:09:54Z branch=fix/db-sync-verify-retry-and-stale-tmp - class WS_CLASS
- `db-sync-to-mirror.yml` run 51582338955 2026-12-24T12:11:44Z branch=main - class WS_CLASS
- `crypto-winner-scan.yml` run 51583115129 2026-12-24T12:16:29Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
