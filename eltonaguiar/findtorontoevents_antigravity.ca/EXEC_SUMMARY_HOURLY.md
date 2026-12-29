# Executive summary - full workflow coverage (2026-12-29T22:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 14
- scheduled `alpha-engine-fast.yml` PENDING run 52624663504 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 52605000955 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52624451044 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52626438023 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52624734754 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `pead-shadow-collector.yml` PENDING run 52625128730 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52624135466 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52626404340 IN_PROGRESS
- scheduled `sleeve-daily.yml` PENDING run 52626376596 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` PENDING run 52626385093 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 417 |
| RED | 6 |
| PENDING | 9 |
| SKIPPED | 2 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **437 of 460** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 6 - alpha-engine-live.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, deploy-battleground-ftp.yml, genome-daily-pipeline.yml, torontoevent-spike-scanner.yml
- newly pending: 4

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `pead-shadow-collector.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `sleeve-daily.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52624663504
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=52605000955
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52624451044
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52624734754
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `pead-shadow-collector.yml` owner=unassigned latest=IN_PROGRESS run=52625128730
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52624135466
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52626404340
- `sleeve-daily.yml` owner=unassigned latest=IN_PROGRESS run=52626376596
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408
- 2026-12-29T20:15:59Z `audit-dashboard.yml` run 52605000955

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
