# Executive summary - full workflow coverage (2026-12-29T16:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 13
- scheduled `alpha-engine-fast.yml` PENDING run 52561145799 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 52561905667 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52561743999 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `ci-tests.yml` PENDING run 52562555673 QUEUED
- scheduled `db-sync-tmp-reaper.yml` PENDING run 52562551145 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52560939330 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52561966041 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52561270192 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `test-portfolios.yml` PENDING run 52562623184 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 419 |
| RED | 5 |
| PENDING | 9 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **436 of 460** (green, or non-green with an established cause). Still needing a log read: **24**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 5 - alpha-engine-live.yml, copy-trader-intelligence.yml, db-freshness-guardian.yml, genome-daily-pipeline.yml, signal-integrator.yml
- newly pending: 6

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52561145799
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52561905667
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52561743999
- `ci-tests.yml` owner=unassigned latest=QUEUED run=52562555673
- `db-sync-tmp-reaper.yml` owner=unassigned latest=IN_PROGRESS run=52562551145
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52560939330
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52561966041
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52561270192
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52562623184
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
