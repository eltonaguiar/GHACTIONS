# Executive summary - full workflow coverage (2026-12-27T08:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 335; of those not green: 19
- scheduled `actions-failure-guardian.yml` RED run 52077493831 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 52079962423 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 52080370541 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52080287643 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` PENDING run 52069163562 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52080245147 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52079875980 IN_PROGRESS
- scheduled `gha-queue-audit.yml` PENDING run 52080589918 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52080422106 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52080096306 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52080409741 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` RED run 52032346754 FAILURE
- scheduled `test-portfolios.yml` PENDING run 52080777551 IN_PROGRESS
- scheduled `update-creator-news.yml` RED run 52070175398 FAILURE
- scheduled `walk-forward-backtest.yml` PENDING run 52080450507 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 411 |
| RED | 8 |
| PENDING | 12 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **429 of 458** (green, or non-green with an established cause). Still needing a log read: **29**.

## Changes since the previous check

- new RED: 1 - actions-failure-guardian.yml
- turned GREEN: 5 - alpha-engine-live.yml, copy-trader-intelligence.yml, db-backup-email.yml, db-sync-to-mirror.yml, signal-integrator.yml
- newly pending: 9

## Active scheduled workflows needing attention: 18 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `update-creator-news.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-queue-audit.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `walk-forward-backtest.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=FAILURE run=52077493831
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52079962423
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52080370541
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52080287643
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52080245147
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52079875980
- `gha-queue-audit.yml` owner=unassigned latest=IN_PROGRESS run=52080589918
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52080422106
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52080096306
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52080409741
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=52032346754
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52080777551
- `update-creator-news.yml` owner=unassigned latest=FAILURE run=52070175398
- `walk-forward-backtest.yml` owner=unassigned latest=IN_PROGRESS run=52080450507
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T00:35:30Z `strategy-exploration.yml` run 52032346754
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750
- 2026-12-27T06:40:15Z `update-creator-news.yml` run 52070175398
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975
- 2026-12-27T07:51:06Z `actions-failure-guardian.yml` run 52077493831
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-spike-scanner.yml` run 52075699233 2026-12-27T07:33:40Z branch=main - class RESTORED
- `actions-failure-guardian.yml` run 52077493831 2026-12-27T07:51:06Z branch=main - class NEEDS_LOG
- `auto-shutdown-monitor.yml` run 52080112806 2026-12-27T08:15:53Z branch=main - class GUARD_OK

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
