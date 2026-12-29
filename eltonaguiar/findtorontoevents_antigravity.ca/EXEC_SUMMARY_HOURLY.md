# Executive summary - full workflow coverage (2026-12-29T11:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 13
- scheduled `alpha-engine-live.yml` PENDING run 52500889124 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52480527341 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 52509728964 IN_PROGRESS
- scheduled `fred-macro-refresh.yml` RED run 52469362883 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52507943994 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52509728606 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52507722588 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52509766546 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `torontoevent-spike-scanner.yml` RED run 52507156632 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 418 |
| RED | 7 |
| PENDING | 7 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **437 of 460** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 1 - torontoevent-spike-scanner.yml
- turned GREEN: 4 - alpha-engine-fast.yml, live_spike_trading.yml, qa-market-validation.yml, torontoevent-rapid-validation.yml
- newly pending: 4

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `fred-macro-refresh.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52500889124
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52480527341
- `ci-tests.yml` owner=unassigned latest=CANCELLED run=52493022907
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52509728964
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `fred-macro-refresh.yml` owner=unassigned latest=FAILURE run=52469362883
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52507943994
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52507722588
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52509766546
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
- 2026-12-29T07:02:45Z `fred-macro-refresh.yml` run 52469362883
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408
- 2026-12-29T11:05:43Z `torontoevent-spike-scanner.yml` run 52507156632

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
