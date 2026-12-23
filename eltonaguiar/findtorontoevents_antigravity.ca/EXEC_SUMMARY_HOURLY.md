# Executive summary - full workflow coverage (2026-12-23T04:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 322; of those not green: 14
- scheduled `analyst-tracker.yml` PENDING run 51245700627 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51245545941 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51244844973 IN_PROGRESS
- scheduled `gha-queue-audit.yml` PENDING run 51246011713 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51245806465 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51245231082 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51246105130 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 51245747204 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51244509330 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51245794681 IN_PROGRESS
- scheduled `self_optimizing_trading.yml` PENDING run 51245772711 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 408 |
| RED | 2 |
| PENDING | 11 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **426 of 443** (green, or non-green with an established cause). Still needing a log read: **17**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 5 - copy-trader-intelligence.yml, genome-daily-pipeline.yml, scrape-events.yml, signal-quality-monitor.yml, torontoevent-spike-scanner.yml
- newly pending: 7

## Active scheduled workflows needing attention: 13 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-queue-audit.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51245700627
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51245545941
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51244844973
- `gha-queue-audit.yml` owner=unassigned latest=IN_PROGRESS run=51246011713
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51245806465
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51245231082
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51246105130
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51245747204
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51244509330
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51245794681
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `self_optimizing_trading.yml` owner=unassigned latest=IN_PROGRESS run=51245772711
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-23T00:41:44Z `statistical_validation.yml` run 51210797917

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
