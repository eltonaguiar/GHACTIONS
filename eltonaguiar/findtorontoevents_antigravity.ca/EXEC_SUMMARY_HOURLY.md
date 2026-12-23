# Executive summary - full workflow coverage (2026-12-23T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 323; of those not green: 19
- scheduled `alpha-engine-fast.yml` PENDING run 51226435959 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 51226793628 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51226942081 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 51226730651 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51226233451 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 51208576763 CANCELLED
- scheduled `hindsight-learner.yml` PENDING run 51227016247 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51226540686 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51226962998 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51226719140 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 51226985880 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51225961369 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51226957463 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51225768342 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51227046160 IN_PROGRESS
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 402 |
| RED | 3 |
| PENDING | 14 |
| SKIPPED | 2 |
| CANCELLED | 6 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **421 of 443** (green, or non-green with an established cause). Still needing a log read: **22**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 7 - alpha-engine-live.yml, audit-dashboard.yml, claudes-test-portfolios.yml, gha-log-archive.yml, ops-db-egress-probe-hosted.yml, signal-integrator.yml, torontoevent-deploy-riseoftheclaw.yml
- newly pending: 12

## Active scheduled workflows needing attention: 18 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51226435959
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=51226793628
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51226942081
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51226730651
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51226233451
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=51208576763
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51227016247
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51226540686
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51226962998
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=51226719140
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51226985880
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=51225961369
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51226957463
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51225768342
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51227046160
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-23T00:41:44Z `statistical_validation.yml` run 51210797917

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `actions-failure-guardian.yml` run 51217618657 2026-12-23T01:21:55Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
