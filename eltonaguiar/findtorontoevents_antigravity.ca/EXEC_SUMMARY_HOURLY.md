# Executive summary - full workflow coverage (2026-12-25T04:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 459 (409 active, 50 disabled). Reviewable: 455 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 323; of those not green: 12
- scheduled `alpha-engine-fast.yml` PENDING run 51722888607 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51723392619 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51723299109 IN_PROGRESS
- scheduled `claude-gainer-tracker.yml` PENDING run 51722781956 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51722726477 IN_PROGRESS
- scheduled `gha-quality-framework.yml` RED run 51694786220 FAILURE
- scheduled `gha-queue-audit.yml` PENDING run 51723646689 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51723439321 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51723026454 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `statistical_validation.yml` RED run 51695814779 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 411 |
| RED | 10 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 18 |
| NEVER RAN | 3 |

End-to-end reviewed: **432 of 455** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 1 - torontoevent-deploy-live-monitor.yml
- turned GREEN: 10 - backtest-and-deploy.yml, copy-trader-intelligence.yml, db-sync-tmp-reaper.yml, deploy-battleground-ftp.yml, deploy-findcryptopairs-ftp.yml, genome-daily-pipeline.yml, low-score-tracker.yml, torontoevent-backtest-and-deploy.yml
- newly pending: 6

## Active scheduled workflows needing attention: 11 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-queue-audit.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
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
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51722888607
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51723392619
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51723299109
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=51720931836
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51722726477
- `gha-queue-audit.yml` owner=unassigned latest=IN_PROGRESS run=51723646689
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51723439321
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51723026454
- `ops-ftp-get.yml` owner=unassigned latest=FAILURE run=51719850362
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-deploy-live-monitor.yml` owner=unassigned latest=FAILURE run=51720931777
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-25T00:33:43Z `gha-quality-framework.yml` run 51694786220
- 2026-12-25T00:41:38Z `statistical_validation.yml` run 51695814779
- 2026-12-25T01:43:21Z `db-backup-email.yml` run 51703790233
- 2026-12-25T03:50:09Z `ops-ftp-get.yml` run 51719850362
- 2026-12-25T03:59:22Z `deploy-fc-api-hotfix.yml` run 51720931836
- 2026-12-25T03:59:22Z `torontoevent-deploy-live-monitor.yml` run 51720931777

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-tmp-reaper.yml` run 51716431597 2026-12-25T03:22:44Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-riseoftheclaw.yml` run 51716777958 2026-12-25T03:25:26Z branch=main - class LOW_IMPACT
- `db-sync-tmp-reaper.yml` run 51717490472 2026-12-25T03:31:03Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51718416049 2026-12-25T03:38:24Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51718738801 2026-12-25T03:41:04Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51718751778 2026-12-25T03:41:10Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51719258771 2026-12-25T03:45:17Z branch=main - class NEEDS_LOG
- `zz_tmp_home113_fix_htaccess.yml` run 51719428017 2026-12-25T03:46:39Z branch=eltonaguiar/task-f4cc4d380ee0 - class NEEDS_LOG
- `ops-ftp-get.yml` run 51719850362 2026-12-25T03:50:09Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51720395228 2026-12-25T03:54:43Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51720931836 2026-12-25T03:59:22Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-live-monitor.yml` run 51720931777 2026-12-25T03:59:22Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
