# Executive summary - full workflow coverage (2026-12-24T09:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 325; of those not green: 12
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `audit-dashboard.yml` PENDING run 51544217504 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51543867993 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51550334561 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51532448291 CANCELLED
- scheduled `fetch-movies-v3.yml` RED run 51552161342 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51552935673 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51553064852 IN_PROGRESS
- scheduled `proven-strategies-scanner.yml` CANCELLED run 51549821610 CANCELLED
- scheduled `signal-integrator.yml` PENDING run 51554515498 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 411 |
| RED | 4 |
| PENDING | 5 |
| SKIPPED | 1 |
| CANCELLED | 6 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 443** (green, or non-green with an established cause). Still needing a log read: **13**.

## Changes since the previous check

- new RED: 1 - fetch-movies-v3.yml
- turned GREEN: 16 - alpha-engine-fast.yml, alpha-gainer-capture.yml, analyst-tracker.yml, asterdex-paper-trading.yml, claude-gainer-tracker.yml, crypto-intraday-sim.yml, hindsight-learner.yml, live_spike_trading.yml
- newly pending: 3

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `fetch-movies-v3.yml` | WS_CLASS | 43384 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `proven-strategies-scanner.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51544217504
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51550334561
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51552935673
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51553064852
- `proven-strategies-scanner.yml` owner=unassigned latest=CANCELLED run=51549821610
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51554515498
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml, fetch-movies-v3.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T08:17:16Z `auto-shutdown-monitor.yml` run 51543867993
- 2026-12-24T09:07:47Z `fetch-movies-v3.yml` run 51552161342

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `signal-quality-monitor.yml` run 51549228299 2026-12-24T08:49:57Z branch=fix/sqm-created-at-column - class NEEDS_LOG
- `fetch-movies-v3.yml` run 51552161342 2026-12-24T09:07:47Z branch=main - class WS_CLASS

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
