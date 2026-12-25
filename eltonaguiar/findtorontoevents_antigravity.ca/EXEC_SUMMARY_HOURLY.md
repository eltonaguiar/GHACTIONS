# Executive summary - full workflow coverage (2026-12-25T18:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 13
- scheduled `alpha-engine-fast.yml` PENDING run 51827483836 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `ci-tests.yml` RED run 51813615362 FAILURE
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51827350594 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51827454576 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51828075121 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51827638493 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51828318642 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 51828491313 QUEUED
- scheduled `torontoevent-rapid-validation.yml` RED run 51825796102 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 414 |
| RED | 7 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **433 of 457** (green, or non-green with an established cause). Still needing a log read: **24**.

## Changes since the previous check

- new RED: 1 - torontoevent-rapid-validation.yml
- turned GREEN: 5 - alpha-engine-live.yml, copy-trader-intelligence.yml, signal-integrator.yml, sports-clv-closing-capture.yml, strategy-funnel-hourly.yml
- newly pending: 7

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51827483836
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51813615362
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51827350594
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51827454576
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51828075121
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51827638493
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51828318642
- `ml-battleground-retrain.yml` owner=unassigned latest=IN_PROGRESS run=51828425165
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `test-portfolios.yml` owner=unassigned latest=QUEUED run=51828491313
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T06:39:26Z `statistical_validation.yml` run 51741132142
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-25T16:20:31Z `ci-tests.yml` run 51813615362
- 2026-12-25T18:00:15Z `torontoevent-rapid-validation.yml` run 51825796102

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-rapid-validation.yml` run 51825796102 2026-12-25T18:00:15Z branch=main - class WS_CLASS

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
