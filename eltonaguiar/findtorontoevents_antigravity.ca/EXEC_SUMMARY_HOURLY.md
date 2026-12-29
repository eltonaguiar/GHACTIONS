# Executive summary - full workflow coverage (2026-12-29T18:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 331; of those not green: 15
- scheduled `asterdex-paper-trading.yml` PENDING run 52584324839 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 52583872685 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52583210857 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52583364635 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52584325134 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52583594635 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52584332729 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52583857622 PENDING
- scheduled `multi-asset-scanner.yml` PENDING run 52584337200 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `prediction-market-agents.yml` PENDING run 52584294800 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52584373613 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 417 |
| RED | 5 |
| PENDING | 11 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **434 of 460** (green, or non-green with an established cause). Still needing a log read: **26**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 7 - alpha-engine-live.yml, copy-trader-intelligence.yml, qa-market-validation.yml, signal-integrator.yml, sports-clv-closing-capture.yml, torontoevent-rapid-validation.yml, torontoevent-spike-scanner.yml
- newly pending: 10

## Active scheduled workflows needing attention: 14 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52584324839
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52583872685
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52583210857
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52583364635
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52584325134
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52583594635
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52584332729
- `meta-strategy.yml` owner=unassigned latest=PENDING run=52583857622
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52584337200
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52584294800
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52584373613
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408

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
