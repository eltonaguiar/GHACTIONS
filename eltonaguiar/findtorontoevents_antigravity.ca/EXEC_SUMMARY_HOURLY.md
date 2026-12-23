# Executive summary - full workflow coverage (2026-12-23T20:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 15
- scheduled `alpha-engine-fast.yml` PENDING run 51427794652 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` CANCELLED run 50480385659 CANCELLED
- scheduled `analyst-tracker.yml` PENDING run 51428585876 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51428362810 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51284734348 FAILURE
- scheduled `ci-tests.yml` PENDING run 51429391896 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` CANCELLED run 51272243551 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51427520161 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51428691476 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51427894335 IN_PROGRESS
- scheduled `signal-integrator.yml` PENDING run 51429632865 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `strategy-exploration.yml` RED run 51330924177 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` RED run 51426568326 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 408 |
| RED | 4 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 6 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **427 of 443** (green, or non-green with an established cause). Still needing a log read: **16**.

## Changes since the previous check

- new RED: 1 - torontoevent-spike-scanner.yml
- turned GREEN: 5 - alpha-engine-live.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, gha-log-archive.yml, sports-clv-closing-capture.yml
- newly pending: 5

## Active scheduled workflows needing attention: 13 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| CANCELLED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51427794652
- `alpha-gainer-capture.yml` owner=unassigned latest=CANCELLED run=50480385659
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51428585876
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51428362810
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51429391896
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51427520161
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51428691476
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51427894335
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51429632865
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=51330924177
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T00:41:44Z `statistical_validation.yml` run 51210797917
- 2026-12-23T08:17:19Z `auto-shutdown-monitor.yml` run 51284734348
- 2026-12-23T12:21:22Z `strategy-exploration.yml` run 51330924177
- 2026-12-23T20:06:18Z `torontoevent-spike-scanner.yml` run 51426568326

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `actions-failure-guardian.yml` run 51417710974 2026-12-23T19:21:41Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
