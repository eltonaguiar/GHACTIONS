# Executive summary - full workflow coverage (2026-12-24T14:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 324; of those not green: 14
- scheduled `2hour_challenge.yml` PENDING run 51583326738 IN_PROGRESS
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51602095793 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51601939979 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 51603624694 QUEUED
- scheduled `hindsight-learner.yml` PENDING run 51602862902 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51602238448 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51601548095 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `sidecar-status-update.yml` RED run 51583164128 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51603563108 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `update-creator-news.yml` RED run 51586691557 FAILURE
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

End-to-end reviewed: **425 of 443** (green, or non-green with an established cause). Still needing a log read: **18**.

## Changes since the previous check

- new RED: 3 - sec-edgar-fetch.yml, sidecar-status-update.yml, update-creator-news.yml
- turned GREEN: 29 - alpha-gainer-capture.yml, asterdex-paper-trading.yml, audit-dashboard.yml, claude-gainer-tracker.yml, continuous-improvement-monitor.yml, crypto-intraday-sim.yml, crypto-winner-scan.yml, data-pipeline-test.yml
- newly pending: 2

## Active scheduled workflows needing attention: 13 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `sidecar-status-update.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `update-creator-news.yml` | NEEDS_LOG | - |
| PENDING | `2hour_challenge.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=51583326738
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51602095793
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51603196820
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51601939979
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51602862902
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51602238448
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51601548095
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `sidecar-status-update.yml` owner=unassigned latest=FAILURE run=51583164128
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51603563108
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `update-creator-news.yml` owner=unassigned latest=FAILURE run=51586691557

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T12:16:48Z `sidecar-status-update.yml` run 51583164128
- 2026-12-24T12:38:29Z `update-creator-news.yml` run 51586691557
- 2026-12-24T12:47:00Z `auto-shutdown-monitor.yml` run 51588069411
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-to-mirror.yml` run 51584553128 2026-12-24T12:25:23Z branch=main - class WS_CLASS
- `actions-failure-guardian.yml` run 51584821374 2026-12-24T12:27:03Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51585584897 2026-12-24T12:31:39Z branch=main - class WS_CLASS
- `deploy-health-watchdog.yml` run 51586028347 2026-12-24T12:34:23Z branch=main - class NEEDS_LOG
- `update-creator-news.yml` run 51586691557 2026-12-24T12:38:29Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51588055988 2026-12-24T12:46:54Z branch=main - class NEEDS_LOG
- `auto-shutdown-monitor.yml` run 51588069411 2026-12-24T12:47:00Z branch=main - class GUARD_OK
- `actions-failure-guardian.yml` run 51588785067 2026-12-24T12:51:27Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51589533963 2026-12-24T12:56:12Z branch=main - class WS_CLASS
- `sec-edgar-fetch.yml` run 51592214982 2026-12-24T13:12:38Z branch=main - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51592479819 2026-12-24T13:14:15Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51592568914 2026-12-24T13:14:48Z branch=main - class NEEDS_LOG
- `low-score-tracker.yml` run 51593260612 2026-12-24T13:18:58Z branch=main - class NEEDS_LOG
- `actions-failure-guardian.yml` run 51593858242 2026-12-24T13:22:34Z branch=main - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51598264681 2026-12-24T13:49:35Z branch=main - class WS_CLASS
- `deploy-health-watchdog.yml` run 51598545234 2026-12-24T13:51:18Z branch=main - class NEEDS_LOG
- `auto-shutdown-monitor.yml` run 51599040954 2026-12-24T13:54:24Z branch=feat/monitor-diagnosis - class GUARD_OK
- `auto-shutdown-monitor.yml` run 51600010622 2026-12-24T14:00:26Z branch=feat/monitor-diagnosis - class GUARD_OK
- `ci-tests.yml` run 51600019175 2026-12-24T14:00:29Z branch=feat/monitor-diagnosis - class NEEDS_LOG
- `auto-shutdown-monitor.yml` run 51601406781 2026-12-24T14:08:38Z branch=feat/monitor-diagnosis - class GUARD_OK
- `auto-shutdown-monitor.yml` run 51602418589 2026-12-24T14:14:37Z branch=feat/monitor-diagnosis - class GUARD_OK
- `f821-gate.yml` run 51603093853 2026-12-24T14:18:29Z branch=fix/gate-spelling-identity - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
