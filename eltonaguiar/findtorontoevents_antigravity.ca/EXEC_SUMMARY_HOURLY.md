# Executive summary - full workflow coverage (2026-12-29T21:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 16
- scheduled `alpha-engine-live.yml` PENDING run 52606862939 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 52605000955 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 52616406830 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 52612136198 IN_PROGRESS
- scheduled `deploy-battleground-ftp.yml` RED run 52613793797 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52614463056 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52614518047 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52616471667 QUEUED
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52614084009 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52616421102 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` PENDING run 52616370086 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `torontoevent-spike-scanner.yml` RED run 52613709449 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 415 |
| RED | 8 |
| PENDING | 9 |
| SKIPPED | 2 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **436 of 460** (green, or non-green with an established cause). Still needing a log read: **24**.

## Changes since the previous check

- new RED: 3 - audit-dashboard.yml, deploy-battleground-ftp.yml, torontoevent-spike-scanner.yml
- turned GREEN: 7 - alpha-engine-fast.yml, analyst-tracker.yml, ci-tests.yml, db-sync-tmp-reaper.yml, hindsight-learner.yml, live_spike_trading.yml, test-portfolios.yml
- newly pending: 7

## Active scheduled workflows needing attention: 14 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `sports-clv-closing-capture.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52606862939
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=52605000955
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52616406830
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52612136198
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=52613793797
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52614463056
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52614518047
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52614084009
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52616421102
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
- 2026-12-29T21:05:46Z `torontoevent-spike-scanner.yml` run 52613709449
- 2026-12-29T21:06:14Z `deploy-battleground-ftp.yml` run 52613793797

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `deploy-competition-to-site.yml` run 52612092780 2026-12-29T20:56:27Z branch=main - class WS_CLASS
- `deploy-battleground-ftp.yml` run 52613793797 2026-12-29T21:06:14Z branch=main - class NEEDS_LOG
- `deploy-competition-to-site.yml` run 52613918968 2026-12-29T21:06:58Z branch=main - class WS_CLASS

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
