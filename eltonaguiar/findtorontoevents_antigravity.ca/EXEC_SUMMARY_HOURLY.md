# Executive summary - full workflow coverage (2026-12-23T03:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 322; of those not green: 12
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51232862928 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51235584291 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51235586984 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51236374288 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51236736012 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51236403189 IN_PROGRESS
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `signal-quality-monitor.yml` PENDING run 51236317782 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` PENDING run 51234572052 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 409 |
| RED | 3 |
| PENDING | 8 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **429 of 443** (green, or non-green with an established cause). Still needing a log read: **14**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 11 - alpha-engine-fast.yml, alpha-gainer-capture.yml, asterdex-paper-trading.yml, crypto-intraday-sim.yml, live_spike_trading.yml, master-automation-scheduler.yml, meta-strategy.yml, multi-asset-scanner.yml
- newly pending: 4

## Active scheduled workflows needing attention: 11 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51232862928
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51235584291
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51235586984
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51236374288
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51236736012
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51236403189
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=51236317782
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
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
