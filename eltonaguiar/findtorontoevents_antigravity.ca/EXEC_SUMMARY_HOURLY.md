# Executive summary - full workflow coverage (2026-12-25T05:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 327; of those not green: 14
- scheduled `ab_analysis.yml` PENDING run 51731078681 IN_PROGRESS
- scheduled `alpha-engine-live.yml` PENDING run 51724608358 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 51728089618 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 51725671208 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51729960053 IN_PROGRESS
- scheduled `gha-quality-framework.yml` RED run 51694786220 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 51729655654 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51731258995 QUEUED
- scheduled `sports-clv-closing-capture.yml` RED run 51730124112 FAILURE
- scheduled `statistical_validation.yml` RED run 51695814779 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 51731159835 IN_PROGRESS
- scheduled `torontoevent-rapid-validation.yml` RED run 51728483937 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 410 |
| RED | 11 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 20 |
| NEVER RAN | 3 |

End-to-end reviewed: **432 of 457** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 2 - sports-clv-closing-capture.yml, torontoevent-rapid-validation.yml
- turned GREEN: 7 - alpha-engine-fast.yml, analyst-tracker.yml, audit-dashboard.yml, claude-gainer-tracker.yml, gha-queue-audit.yml, hindsight-learner.yml, live_spike_trading.yml
- newly pending: 7

## Active scheduled workflows needing attention: 13 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `ab_analysis.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ab_analysis.yml` owner=unassigned latest=IN_PROGRESS run=51731078681
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51724608358
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51728089618
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=51720931836
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51729960053
- `ops-ftp-get.yml` owner=unassigned latest=FAILURE run=51719850362
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51729655654
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `signal-integrator.yml` owner=unassigned latest=QUEUED run=51731258995
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51731159835
- `torontoevent-deploy-live-monitor.yml` owner=unassigned latest=FAILURE run=51720931777
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-25T00:33:43Z `gha-quality-framework.yml` run 51694786220
- 2026-12-25T00:41:38Z `statistical_validation.yml` run 51695814779
- 2026-12-25T03:50:09Z `ops-ftp-get.yml` run 51719850362
- 2026-12-25T03:59:22Z `deploy-fc-api-hotfix.yml` run 51720931836
- 2026-12-25T03:59:22Z `torontoevent-deploy-live-monitor.yml` run 51720931777
- 2026-12-25T05:00:18Z `torontoevent-rapid-validation.yml` run 51728483937
- 2026-12-25T05:13:08Z `sports-clv-closing-capture.yml` run 51730124112

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `ci-tests.yml` run 51725218847 2026-12-25T04:33:25Z branch=eltonaguiar/h148-ensure-tables-collation - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51725895737 2026-12-25T04:38:55Z branch=main - class RECURRING_BY_DESIGN
- `sports-clv-closing-capture.yml` run 51727100087 2026-12-25T04:48:41Z branch=main - class RECURRING_BY_DESIGN
- `sports-clv-closing-capture.yml` run 51728201446 2026-12-25T04:57:53Z branch=main - class RECURRING_BY_DESIGN
- `torontoevent-rapid-validation.yml` run 51728483937 2026-12-25T05:00:18Z branch=main - class WS_CLASS
- `sports-clv-closing-capture.yml` run 51730124112 2026-12-25T05:13:08Z branch=main - class RECURRING_BY_DESIGN

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
