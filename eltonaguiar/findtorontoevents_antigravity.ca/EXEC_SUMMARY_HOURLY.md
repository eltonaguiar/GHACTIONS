# Executive summary - full workflow coverage (2026-12-24T08:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 325; of those not green: 23
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51543697977 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 51544199728 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51544390721 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51544418238 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51544217504 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51543867993 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 51543508705 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 51543986940 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51532448291 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51543438216 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51544464844 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51543853519 IN_PROGRESS
- scheduled `live_trading_canada.yml` PENDING run 51544386886 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51544421120 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 51544432589 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51544388631 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51542997181 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51544493403 IN_PROGRESS
- scheduled `self_optimizing_trading.yml` PENDING run 51544467664 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 51544419092 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 400 |
| RED | 3 |
| PENDING | 18 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **419 of 443** (green, or non-green with an established cause). Still needing a log read: **24**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 14 - ci-tests.yml, cross-db-audit.yml, data-pipeline-test.yml, deploy-riseoftheclaw.yml, genome-daily-pipeline.yml, hub-sync.yml, kimi-goldmine-collector.yml, now-scanner.yml
- newly pending: 13

## Active scheduled workflows needing attention: 22 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `live_trading_canada.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51543697977
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=51544199728
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51544390721
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51544418238
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51544217504
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51543986940
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51543438216
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51544464844
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51543853519
- `live_trading_canada.yml` owner=unassigned latest=IN_PROGRESS run=51544386886
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51544421120
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51544432589
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51544388631
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51542997181
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51544493403
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `self_optimizing_trading.yml` owner=unassigned latest=IN_PROGRESS run=51544467664
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=51544419092
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T08:17:16Z `auto-shutdown-monitor.yml` run 51543867993

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `auto-shutdown-monitor.yml` run 51543867993 2026-12-24T08:17:16Z branch=main - class GUARD_OK

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
