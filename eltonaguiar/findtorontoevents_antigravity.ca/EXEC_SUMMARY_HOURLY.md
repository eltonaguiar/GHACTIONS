# Executive summary - full workflow coverage (2026-12-27T15:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 17
- scheduled `alpha-engine-live.yml` PENDING run 52122509258 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 52129333494 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 52126302844 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52127822582 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52127921517 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52129363280 IN_PROGRESS
- scheduled `mercury2-scan.yml` CANCELLED run 52125141438 CANCELLED
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52129331431 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` PENDING run 52129274503 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` RED run 52107489114 FAILURE
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 52129463645 IN_PROGRESS
- scheduled `torontoevent-spike-scanner.yml` RED run 52127345844 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 8 |
| PENDING | 9 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **435 of 459** (green, or non-green with an established cause). Still needing a log read: **24**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 3 - alpha-engine-fast.yml, ci-tests.yml, live_spike_trading.yml
- newly pending: 5

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `mercury2-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `sports-clv-closing-capture.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52122509258
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52129333494
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52126302844
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52127822582
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52127921517
- `mercury2-scan.yml` owner=unassigned latest=CANCELLED run=52125141438
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52129331431
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=52107489114
- `torontoevent-deploy-competition.yml` owner=unassigned latest=CANCELLED run=52122312040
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
- 2026-12-27T12:19:23Z `strategy-exploration.yml` run 52107489114
- 2026-12-27T15:05:17Z `torontoevent-spike-scanner.yml` run 52127345844

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-spike-scanner.yml` run 52127345844 2026-12-27T15:05:17Z branch=main - class RESTORED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
