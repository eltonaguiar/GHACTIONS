# Executive summary - full workflow coverage (2026-12-23T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 326; of those not green: 22
- scheduled `alpha-engine-fast.yml` PENDING run 51264781294 IN_PROGRESS
- scheduled `alpha-verify-predictions.yml` PENDING run 51264923976 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51245545941 FAILURE
- scheduled `audit-impact-tracker.yml` PENDING run 51264920006 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `cross-db-audit.yml` PENDING run 51264802160 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 51264854308 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 51264738883 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51264571929 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51264719337 IN_PROGRESS
- scheduled `kimi-goldmine-collector.yml` PENDING run 51264965330 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51264877192 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51261003836 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 51264745211 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51264151523 IN_PROGRESS
- scheduled `portfolio-tracker.yml` PENDING run 51265082285 QUEUED
- scheduled `qa-market-validation.yml` PENDING run 51263861105 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 51264809323 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 51264752332 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` PENDING run 51263115429 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 399 |
| RED | 3 |
| PENDING | 18 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **419 of 443** (green, or non-green with an established cause). Still needing a log read: **24**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 3 - ab_analysis.yml, copy-trader-intelligence.yml, signal-integrator.yml
- newly pending: 17

## Active scheduled workflows needing attention: 20 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-verify-predictions.yml` | NEEDS_LOG | - |
| PENDING | `audit-impact-tracker.yml` | NEEDS_LOG | - |
| PENDING | `cross-db-audit.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `kimi-goldmine-collector.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `portfolio-tracker.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51264781294
- `alpha-verify-predictions.yml` owner=unassigned latest=IN_PROGRESS run=51264923976
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51245545941
- `audit-impact-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51264920006
- `cross-db-audit.yml` owner=unassigned latest=IN_PROGRESS run=51264802160
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=51264854308
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=51264738883
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51264571929
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51264719337
- `kimi-goldmine-collector.yml` owner=unassigned latest=IN_PROGRESS run=51264965330
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51264877192
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=51261003836
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51264745211
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=51264151523
- `portfolio-tracker.yml` owner=unassigned latest=QUEUED run=51265082285
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51263861105
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=51264809323
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=51264752332
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml, deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-23T00:41:44Z `statistical_validation.yml` run 51210797917
- 2026-12-23T04:17:32Z `audit-dashboard.yml` run 51245545941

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
