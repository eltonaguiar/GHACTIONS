# Executive summary - full workflow coverage (2026-12-29T10:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 12
- scheduled `alpha-engine-fast.yml` PENDING run 52498424098 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52480527341 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `fred-macro-refresh.yml` RED run 52469362883 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52498255330 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52498575772 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52497889351 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52499993813 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `torontoevent-rapid-validation.yml` RED run 52496410079 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 419 |
| RED | 7 |
| PENDING | 6 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **437 of 460** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 1 - torontoevent-rapid-validation.yml
- turned GREEN: 7 - alpha-engine-live.yml, copy-trader-intelligence.yml, genome-daily-pipeline.yml, hindsight-learner.yml, low-score-tracker.yml, test-portfolios.yml, torontoevent-spike-scanner.yml
- newly pending: 5

## Active scheduled workflows needing attention: 11 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `fred-macro-refresh.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52498424098
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52480527341
- `ci-tests.yml` owner=unassigned latest=CANCELLED run=52493022907
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `fred-macro-refresh.yml` owner=unassigned latest=FAILURE run=52469362883
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52498255330
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52498575772
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52497889351
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52499993813
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631
- 2026-12-29T07:02:45Z `fred-macro-refresh.yml` run 52469362883
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408
- 2026-12-29T10:00:06Z `torontoevent-rapid-validation.yml` run 52496410079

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
