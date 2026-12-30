# Executive summary - full workflow coverage (2026-12-30T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 18
- scheduled `alpha-engine-fast.yml` PENDING run 52661481060 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52661991579 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52646731294 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 52661772169 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52661413142 IN_PROGRESS
- scheduled `dynamic-universe.yml` PENDING run 52661968894 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52661287394 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52662036293 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52661521512 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52661986723 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52662009984 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `prediction-market-agents.yml` PENDING run 52661975425 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52662060501 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `signal-quality-monitor.yml` PENDING run 52661980036 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52648023229 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 5 |
| PENDING | 15 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 460** (green, or non-green with an established cause). Still needing a log read: **30**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 9 - alpha-engine-live.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, dynamic-alpha-engine.yml, gha-log-archive.yml, qa-market-validation.yml, signal-integrator.yml, torontoevent-deploy-riseoftheclaw.yml
- newly pending: 13

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52661481060
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52661991579
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52646731294
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=52660615666
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52661772169
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52661413142
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=52661968894
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52661287394
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52662036293
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52661521512
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52661986723
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52662009984
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52661975425
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52662060501
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52661980036
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408
- 2026-12-30T00:41:56Z `statistical_validation.yml` run 52648023229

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
