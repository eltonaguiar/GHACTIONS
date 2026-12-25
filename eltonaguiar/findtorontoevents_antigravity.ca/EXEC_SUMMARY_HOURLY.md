# Executive summary - full workflow coverage (2026-12-25T03:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 457 (407 active, 50 disabled). Reviewable: 453 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 323; of those not green: 12
- scheduled `copy-trader-intelligence.yml` PENDING run 51713108297 IN_PROGRESS
- scheduled `db-sync-tmp-reaper.yml` RED run 51715176484 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51714576838 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51715252231 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51715308443 IN_PROGRESS
- scheduled `gha-quality-framework.yml` RED run 51694786220 FAILURE
- scheduled `hindsight-learner.yml` PENDING run 51715871716 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51716212064 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `statistical_validation.yml` RED run 51695814779 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-rapid-validation.yml` RED run 51713499608 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 408 |
| RED | 15 |
| PENDING | 5 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 16 |
| NEVER RAN | 3 |

End-to-end reviewed: **430 of 453** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 5 - db-backup-email.yml, db-sync-tmp-reaper.yml, deploy-battleground-ftp.yml, deploy-findcryptopairs-ftp.yml, torontoevent-rapid-validation.yml
- turned GREEN: 12 - alpha-engine-fast.yml, asterdex-paper-trading.yml, crypto-intraday-sim.yml, daily-feed-summary.yml, deploy-competition-to-site.yml, live_spike_trading.yml, master-automation-scheduler.yml, multi-asset-scanner.yml
- newly pending: 3

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51713108297
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=51715176484
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51714576838
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=51683249846
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51715780258
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51715252231
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51715308443
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51715871716
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51716212064
- `ops-ftp-get.yml` owner=unassigned latest=FAILURE run=51713938460
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-backtest-and-deploy.yml` owner=unassigned latest=FAILURE run=51680141188
- `torontoevent-deploy-competition.yml` owner=unassigned latest=CANCELLED run=51709447198
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 3 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-24T22:41:25Z `backtest-and-deploy.yml` run 51680140899
- 2026-12-24T22:41:25Z `torontoevent-backtest-and-deploy.yml` run 51680141188
- 2026-12-24T23:04:53Z `deploy-fc-api-hotfix.yml` run 51683249846
- 2026-12-25T00:33:43Z `gha-quality-framework.yml` run 51694786220
- 2026-12-25T00:41:38Z `statistical_validation.yml` run 51695814779
- 2026-12-25T01:43:21Z `db-backup-email.yml` run 51703790233
- 2026-12-25T03:00:07Z `torontoevent-rapid-validation.yml` run 51713499608
- 2026-12-25T03:03:24Z `ops-ftp-get.yml` run 51713938460
- 2026-12-25T03:08:15Z `deploy-battleground-ftp.yml` run 51714576838
- 2026-12-25T03:12:58Z `db-sync-tmp-reaper.yml` run 51715176484
- 2026-12-25T03:17:37Z `deploy-findcryptopairs-ftp.yml` run 51715780258

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-tmp-reaper.yml` run 51709492600 2026-12-25T02:28:12Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51711086976 2026-12-25T02:40:36Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51712855343 2026-12-25T02:54:43Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51713257245 2026-12-25T02:58:04Z branch=main - class NEEDS_LOG
- `torontoevent-rapid-validation.yml` run 51713499608 2026-12-25T03:00:07Z branch=main - class WS_CLASS
- `ops-ftp-get.yml` run 51713649843 2026-12-25T03:01:10Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51713667407 2026-12-25T03:01:18Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51713816873 2026-12-25T03:02:28Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51713831106 2026-12-25T03:02:35Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51713909099 2026-12-25T03:03:10Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51713923297 2026-12-25T03:03:17Z branch=main - class NEEDS_LOG
- `ops-ftp-get.yml` run 51713938460 2026-12-25T03:03:24Z branch=main - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 51714576838 2026-12-25T03:08:15Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51715176484 2026-12-25T03:12:58Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51715780258 2026-12-25T03:17:37Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
