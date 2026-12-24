# Executive summary - full workflow coverage (2026-12-24T10:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 325; of those not green: 13
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51562973017 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51544217504 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51543867993 FAILURE
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51532448291 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51562792784 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51563895462 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51563150240 IN_PROGRESS
- scheduled `proven-strategies-scanner.yml` CANCELLED run 51549821610 CANCELLED
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 51564600969 IN_PROGRESS
- scheduled `torontoevent-spike-scanner.yml` RED run 51561999148 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 410 |
| RED | 4 |
| PENDING | 6 |
| SKIPPED | 1 |
| CANCELLED | 6 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **429 of 443** (green, or non-green with an established cause). Still needing a log read: **14**.

## Changes since the previous check

- new RED: 1 - torontoevent-spike-scanner.yml
- turned GREEN: 4 - copy-trader-intelligence.yml, fetch-movies-v3.yml, genome-daily-pipeline.yml, signal-integrator.yml
- newly pending: 4

## Active scheduled workflows needing attention: 11 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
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
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51562973017
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51544217504
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51562792784
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51563895462
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51563150240
- `proven-strategies-scanner.yml` owner=unassigned latest=CANCELLED run=51549821610
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51564600969

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T08:17:16Z `auto-shutdown-monitor.yml` run 51543867993
- 2026-12-24T10:06:08Z `torontoevent-spike-scanner.yml` run 51561999148

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-spike-scanner.yml` run 51561999148 2026-12-24T10:06:08Z branch=main - class RESTORED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
