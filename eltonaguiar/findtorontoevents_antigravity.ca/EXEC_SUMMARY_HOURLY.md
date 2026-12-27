# Executive summary - full workflow coverage (2026-12-27T12:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 25
- scheduled `adaptive-trust-tuner.yml` PENDING run 52107654368 IN_PROGRESS
- scheduled `alpha-engine-fast.yml` PENDING run 52107100503 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 52107518783 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52107421858 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 52106972191 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52107318153 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52106974574 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52107061631 IN_PROGRESS
- scheduled `gha-quality-framework.yml` RED run 52107489723 FAILURE
- scheduled `gha-queue-audit.yml` PENDING run 52107751588 QUEUED
- scheduled `hindsight-learner.yml` PENDING run 52107562847 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52107178620 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52107326345 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52107531090 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `prediction-market-agents.yml` PENDING run 52107492693 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52106625696 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52107570854 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 52107556194 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52107514975 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` PENDING run 52107489114 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 406 |
| RED | 7 |
| PENDING | 19 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **426 of 459** (green, or non-green with an established cause). Still needing a log read: **33**.

## Changes since the previous check

- new RED: 1 - gha-quality-framework.yml
- turned GREEN: 9 - ci-tests.yml, ci.yml, copy-trader-intelligence.yml, schedule-guard-gate.yml, signal-integrator.yml, test-portfolios.yml, update-creator-news.yml, workflow-lint.yml
- newly pending: 17

## Active scheduled workflows needing attention: 24 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `adaptive-trust-tuner.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-queue-audit.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `adaptive-trust-tuner.yml` owner=unassigned latest=IN_PROGRESS run=52107654368
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52107100503
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52107518783
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52107421858
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52107318153
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52106974574
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52107061631
- `gha-queue-audit.yml` owner=unassigned latest=QUEUED run=52107751588
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52107562847
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52107178620
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52107326345
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52107531090
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52107492693
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52106625696
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52107570854
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975
- `self_optimizing_trading.yml` owner=unassigned latest=IN_PROGRESS run=52107556194

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806
- 2026-12-27T12:19:24Z `gha-quality-framework.yml` run 52107489723

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `gha-quality-framework.yml` run 52107489723 2026-12-27T12:19:24Z branch=main - class FIXED_MERGED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
