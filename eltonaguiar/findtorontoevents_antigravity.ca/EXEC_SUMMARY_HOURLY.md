# Executive summary - full workflow coverage (2026-12-24T17:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 325; of those not green: 15
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-live.yml` PENDING run 51624665557 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 51632259553 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51622929745 IN_PROGRESS
- scheduled `claudes-test-portfolios.yml` PENDING run 51633387184 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 51629475731 IN_PROGRESS
- scheduled `crypto-test-portfolios.yml` CANCELLED run 51625176850 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51631549801 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 51633453474 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51632699061 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51633406849 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51633563076 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 406 |
| RED | 5 |
| PENDING | 10 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **426 of 443** (green, or non-green with an established cause). Still needing a log read: **17**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 7 - alpha-engine-fast.yml, analyst-tracker.yml, check-streamer-status.yml, ci-tests.yml, live_spike_trading.yml, low-score-tracker.yml, quan-engine-live.yml
- newly pending: 6

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `crypto-test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51624665557
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=51632259553
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51622929745
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51633387184
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51629475731
- `crypto-test-portfolios.yml` owner=unassigned latest=CANCELLED run=51625176850
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51631549801
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51632699061
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51633406849
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:05:27Z `db-sync-to-mirror.yml` run 51610971877
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049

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
