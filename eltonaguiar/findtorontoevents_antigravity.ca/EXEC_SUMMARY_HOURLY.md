# Executive summary - full workflow coverage (2026-12-22T23:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 321; of those not green: 13
- scheduled `alpha-engine-live.yml` PENDING run 51186052919 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 51196473578 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 51192015270 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51194454678 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 51170639441 CANCELLED
- scheduled `gha-log-archive.yml` PENDING run 51196529209 IN_PROGRESS
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51196486631 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51196669505 IN_PROGRESS
- scheduled `torontoevent-spike-scanner.yml` RED run 51193611410 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 407 |
| RED | 5 |
| PENDING | 7 |
| SKIPPED | 2 |
| CANCELLED | 6 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 443** (green, or non-green with an established cause). Still needing a log read: **13**.

## Changes since the previous check

- new RED: 1 - torontoevent-spike-scanner.yml
- turned GREEN: 12 - alpha-engine-fast.yml, genome-price-integrity-guard.yml, live_spike_trading.yml, low-score-tracker.yml, mutation-lab.yml, pead-shadow-collector.yml, pod-h201-forward-clock.yml, protected-path-guard.yml
- newly pending: 2

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51186052919
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51196473578
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51192015270
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51194454678
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=51170639441
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51196486631
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-22T23:05:40Z `torontoevent-spike-scanner.yml` run 51193611410

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `gha-log-archive.yml` run 51185189309 2026-12-22T22:21:28Z branch=main - class RESTORED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
