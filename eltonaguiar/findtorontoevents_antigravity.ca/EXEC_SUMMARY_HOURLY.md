# Executive summary - full workflow coverage (2026-12-28T04:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 25
- scheduled `alpha-engine-fast.yml` PENDING run 52222926661 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 52223281565 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 52223424005 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52223398700 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52223304203 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 52222797399 IN_PROGRESS
- scheduled `continuous-improvement-monitor.yml` PENDING run 52223270695 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52223188997 IN_PROGRESS
- scheduled `dynamic-universe.yml` PENDING run 52223344616 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52222734255 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52223488512 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52223056776 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52223377375 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52223413998 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `prediction-market-agents.yml` PENDING run 52223373163 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52223501658 IN_PROGRESS
- scheduled `schema-drift-audit.yml` RED run 52218886922 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 52223476781 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52223396228 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- scheduled `torontoevent-spike-scanner.yml` PENDING run 52221879882 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 405 |
| RED | 7 |
| PENDING | 20 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **426 of 459** (green, or non-green with an established cause). Still needing a log read: **33**.

## Changes since the previous check

- new RED: 1 - schema-drift-audit.yml
- turned GREEN: 5 - copy-trader-intelligence.yml, genome-daily-pipeline.yml, ghcopilot-paper-monitor.yml, signal-engine.yml, torontoevent-deploy-competition.yml
- newly pending: 12

## Active scheduled workflows needing attention: 23 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `schema-drift-audit.yml` | FIXED_VERIFIED | 43384 |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `dynamic-universe.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52222926661
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52223281565
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52223424005
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52223398700
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52223304203
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52223270695
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52223188997
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=52223410179
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `dynamic-universe.yml` owner=unassigned latest=IN_PROGRESS run=52223344616
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52222734255
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52223488512
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52223056776
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52223377375
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52223413998
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52223373163
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52223501658
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T03:42:59Z `schema-drift-audit.yml` run 52218886922

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `schema-drift-audit.yml` run 52218886922 2026-12-28T03:42:59Z branch=main - class FIXED_VERIFIED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
