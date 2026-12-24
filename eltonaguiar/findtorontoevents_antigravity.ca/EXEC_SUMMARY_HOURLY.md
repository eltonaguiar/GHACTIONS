# Executive summary - full workflow coverage (2026-12-24T18:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 322; of those not green: 21
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51641674713 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 51642077938 IN_PROGRESS
- scheduled `crypto-test-portfolios.yml` CANCELLED run 51625176850 CANCELLED
- scheduled `crypto-winner-scan.yml` RED run 51641645660 FAILURE
- scheduled `deploy-health-watchdog.yml` RED run 51642110169 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51641506999 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51641638451 IN_PROGRESS
- scheduled `gha-workflow-census.yml` PENDING run 51642851595 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51642382415 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51641859296 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51642694636 IN_PROGRESS
- scheduled `meme-scanner-v2.yml` RED run 51641952975 FAILURE
- scheduled `meta-strategy.yml` PENDING run 51641963302 PENDING
- scheduled `prediction-market-agents.yml` PENDING run 51642310654 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51641124684 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51642379886 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 51642920084 QUEUED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 398 |
| RED | 7 |
| PENDING | 16 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **416 of 443** (green, or non-green with an established cause). Still needing a log read: **27**.

## Changes since the previous check

- new RED: 3 - crypto-winner-scan.yml, deploy-health-watchdog.yml, meme-scanner-v2.yml
- turned GREEN: 8 - alpha-engine-live.yml, alpha-gainer-capture.yml, audit-dashboard.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, gha-log-archive.yml, signal-integrator.yml, torontoevent-deploy-riseoftheclaw.yml
- newly pending: 14

## Active scheduled workflows needing attention: 20 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `deploy-health-watchdog.yml` | NEEDS_LOG | - |
| RED | `meme-scanner-v2.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-workflow-census.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `crypto-test-portfolios.yml` | NEEDS_LOG | - |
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
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51641674713
- `ci-tests.yml` owner=unassigned latest=QUEUED run=51642185429
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51642077938
- `crypto-test-portfolios.yml` owner=unassigned latest=CANCELLED run=51625176850
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51641645660
- `deploy-health-watchdog.yml` owner=unassigned latest=FAILURE run=51642110169
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51641506999
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51641638451
- `gha-workflow-census.yml` owner=unassigned latest=IN_PROGRESS run=51642851595
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51642382415
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51641859296
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51642694636
- `meme-scanner-v2.yml` owner=unassigned latest=FAILURE run=51641952975
- `meta-strategy.yml` owner=unassigned latest=PENDING run=51641963302
- `ml-battleground-retrain.yml` owner=unassigned latest=IN_PROGRESS run=51642861960
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51642310654
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51641124684
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51642379886
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T18:13:50Z `crypto-winner-scan.yml` run 51641645660
- 2026-12-24T18:15:44Z `meme-scanner-v2.yml` run 51641952975
- 2026-12-24T18:16:44Z `deploy-health-watchdog.yml` run 51642110169

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-to-mirror.yml` run 51635681658 2026-12-24T17:35:28Z branch=main - class WS_CLASS
- `crypto-winner-scan.yml` run 51641645660 2026-12-24T18:13:50Z branch=main - class NEEDS_LOG
- `db-sync-bidirectional.yml` run 51641805744 2026-12-24T18:14:53Z branch=fc/2026-12-24-db-sync-export-bound - class NEEDS_LOG
- `meme-scanner-v2.yml` run 51641952975 2026-12-24T18:15:44Z branch=main - class NEEDS_LOG
- `deploy-health-watchdog.yml` run 51642110169 2026-12-24T18:16:44Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
