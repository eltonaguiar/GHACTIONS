# Executive summary - full workflow coverage (2026-12-27T19:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 17
- scheduled `alpha-engine-live.yml` PENDING run 52152345430 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 52158925962 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 52155951543 IN_PROGRESS
- scheduled `copytrader-tracker.yml` CANCELLED run 52154132065 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 52157385216 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52158950324 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52158393673 IN_PROGRESS
- scheduled `hourly-master-picks.yml` CANCELLED run 52154946361 CANCELLED
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52157194874 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52158929367 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` RED run 52158275756 FAILURE
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 52159003830 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 414 |
| RED | 7 |
| PENDING | 9 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **434 of 459** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 1 - signal-quality-monitor.yml
- turned GREEN: 7 - alpha-engine-fast.yml, genome-daily-pipeline.yml, gha-workflow-census.yml, live_spike_trading.yml, meta-strategy.yml, ml-battleground-retrain.yml, test-portfolios.yml
- newly pending: 7

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `copytrader-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `hourly-master-picks.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52152345430
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52158925962
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52155951543
- `copytrader-tracker.yml` owner=unassigned latest=CANCELLED run=52154132065
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52157385216
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52158393673
- `hourly-master-picks.yml` owner=unassigned latest=CANCELLED run=52154946361
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52157194874
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52158929367
- `signal-quality-monitor.yml` owner=unassigned latest=FAILURE run=52158275756
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806
- 2026-12-27T19:15:47Z `signal-quality-monitor.yml` run 52158275756

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `signal-quality-monitor.yml` run 52158275756 2026-12-27T19:15:47Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
