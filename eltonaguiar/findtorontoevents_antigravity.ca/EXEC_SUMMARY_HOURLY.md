# Executive summary - full workflow coverage (2026-12-24T16:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 325; of those not green: 15
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51622376106 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51623063852 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51622929745 IN_PROGRESS
- scheduled `check-streamer-status.yml` RED run 51608998249 FAILURE
- scheduled `ci-tests.yml` PENDING run 51623624072 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51622239956 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51623077990 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51622486070 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51623451497 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51623130067 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51623808209 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 406 |
| RED | 6 |
| PENDING | 10 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **424 of 443** (green, or non-green with an established cause). Still needing a log read: **19**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 7 - copy-trader-intelligence.yml, deploy-health-watchdog.yml, genome-daily-pipeline.yml, meme-scanner-v2.yml, qa-market-validation.yml, sidecar-status-update.yml, test-portfolios.yml
- newly pending: 7

## Active scheduled workflows needing attention: 14 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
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
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51622376106
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51623063852
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51622929745
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51608998249
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51623624072
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51622239956
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51623077990
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51622486070
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51623451497
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51623130067
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51623808209
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T14:53:46Z `check-streamer-status.yml` run 51608998249
- 2026-12-24T15:05:27Z `db-sync-to-mirror.yml` run 51610971877
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `deploy-health-watchdog.yml` run 51615397327 2026-12-24T15:31:26Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
