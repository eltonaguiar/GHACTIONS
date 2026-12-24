# Executive summary - full workflow coverage (2026-12-24T15:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 324; of those not green: 14
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `check-streamer-status.yml` RED run 51608998249 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51609527687 IN_PROGRESS
- scheduled `deploy-health-watchdog.yml` RED run 51612572911 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51611911106 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51612098545 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51613417532 IN_PROGRESS
- scheduled `meme-scanner-v2.yml` RED run 51612500385 FAILURE
- scheduled `qa-market-validation.yml` RED run 51611588844 FAILURE
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `sidecar-status-update.yml` RED run 51583164128 FAILURE
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 51613673540 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 406 |
| RED | 10 |
| PENDING | 6 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **424 of 443** (green, or non-green with an established cause). Still needing a log read: **19**.

## Changes since the previous check

- new RED: 5 - check-streamer-status.yml, db-sync-to-mirror.yml, deploy-health-watchdog.yml, meme-scanner-v2.yml, qa-market-validation.yml
- turned GREEN: 7 - 2hour_challenge.yml, alpha-engine-fast.yml, gha-log-archive.yml, hindsight-learner.yml, live_spike_trading.yml, signal-integrator.yml, update-creator-news.yml
- newly pending: 4

## Active scheduled workflows needing attention: 14 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `check-streamer-status.yml` | NEEDS_LOG | - |
| RED | `deploy-health-watchdog.yml` | NEEDS_LOG | - |
| RED | `meme-scanner-v2.yml` | NEEDS_LOG | - |
| RED | `qa-market-validation.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `sidecar-status-update.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `check-streamer-status.yml` owner=unassigned latest=FAILURE run=51608998249
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51611755402
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51609527687
- `deploy-health-watchdog.yml` owner=unassigned latest=FAILURE run=51612572911
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51611911106
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51612098545
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51613417532
- `meme-scanner-v2.yml` owner=unassigned latest=FAILURE run=51612500385
- `qa-market-validation.yml` owner=unassigned latest=FAILURE run=51611588844
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `sidecar-status-update.yml` owner=unassigned latest=FAILURE run=51583164128
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51613673540

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T12:16:48Z `sidecar-status-update.yml` run 51583164128
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T14:53:46Z `check-streamer-status.yml` run 51608998249
- 2026-12-24T15:05:27Z `db-sync-to-mirror.yml` run 51610971877
- 2026-12-24T15:09:08Z `qa-market-validation.yml` run 51611588844
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T15:14:27Z `meme-scanner-v2.yml` run 51612500385
- 2026-12-24T15:14:52Z `deploy-health-watchdog.yml` run 51612572911

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `check-streamer-status.yml` run 51608998249 2026-12-24T14:53:46Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51610971877 2026-12-24T15:05:27Z branch=main - class WS_CLASS
- `qa-market-validation.yml` run 51611588844 2026-12-24T15:09:08Z branch=main - class NEEDS_LOG
- `auto-shutdown-monitor.yml` run 51611760049 2026-12-24T15:10:09Z branch=main - class GUARD_OK
- `meme-scanner-v2.yml` run 51612500385 2026-12-24T15:14:27Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51612572911 2026-12-24T15:14:52Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
