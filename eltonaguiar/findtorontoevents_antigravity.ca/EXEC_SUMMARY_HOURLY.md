# Executive summary - full workflow coverage (2026-12-28T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 29
- scheduled `alpha-engine-fast.yml` PENDING run 52208437533 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 52208769240 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52196062664 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `continuous-improvement-monitor.yml` PENDING run 52208759361 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52208712409 IN_PROGRESS
- scheduled `deploy-battleground-ftp.yml` RED run 52207534856 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52208414113 IN_PROGRESS
- scheduled `dynamic-universe.yml` PENDING run 52208825540 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52208326763 IN_PROGRESS
- scheduled `kimi-goldmine-collector.yml` PENDING run 52208569949 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52208575084 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52208846816 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52208668690 IN_PROGRESS
- scheduled `momentum-catcher.yml` PENDING run 52208798977 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52208908771 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 52208414670 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52208028697 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 52208861494 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52207872563 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52208942337 IN_PROGRESS
- scheduled `realtime-challenge.yml` PENDING run 52208919931 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `signal-engine.yml` PENDING run 52208652961 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52208898358 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- scheduled `torontoevent-rapid-validation.yml` RED run 52206194818 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 402 |
| RED | 8 |
| PENDING | 22 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **421 of 459** (green, or non-green with an established cause). Still needing a log read: **38**.

## Changes since the previous check

- new RED: 2 - deploy-battleground-ftp.yml, torontoevent-rapid-validation.yml
- turned GREEN: 6 - alpha-engine-live.yml, copy-trader-intelligence.yml, hindsight-learner.yml, low-score-tracker.yml, signal-integrator.yml, strategy-exploration.yml
- newly pending: 19

## Active scheduled workflows needing attention: 28 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `kimi-goldmine-collector.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `momentum-catcher.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `realtime-challenge.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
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
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52208437533
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52208769240
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52196062664
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52208759361
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52208712409
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=52207534856
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52208414113
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=52208825540
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52208326763
- `kimi-goldmine-collector.yml` owner=unassigned latest=IN_PROGRESS run=52208569949
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52208575084
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52208846816
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52208668690
- `momentum-catcher.yml` owner=unassigned latest=IN_PROGRESS run=52208798977
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52208908771
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52208414670
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52208028697
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52208861494
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52207872563

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T02:00:11Z `torontoevent-rapid-validation.yml` run 52206194818
- 2026-12-28T02:10:49Z `deploy-battleground-ftp.yml` run 52207534856

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `actions-failure-guardian.yml` run 52201769446 2026-12-28T01:22:36Z branch=main - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 52207534856 2026-12-28T02:10:49Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
