# Executive summary - full workflow coverage (2026-12-24T23:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 454 (404 active, 50 disabled). Reviewable: 450 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 320; of those not green: 12
- scheduled `claudes-test-portfolios.yml` PENDING run 51685429027 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 51682212374 IN_PROGRESS
- scheduled `crypto-winner-scan.yml` RED run 51641645660 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51683535486 FAILURE
- scheduled `forward-observations-ingest.yml` RED run 51646137257 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51683971447 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 51685437218 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51685448725 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-rapid-validation.yml` RED run 51682587337 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 405 |
| RED | 15 |
| PENDING | 7 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 14 |
| NEVER RAN | 4 |

End-to-end reviewed: **427 of 450** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 1 - db-backup-email.yml
- turned GREEN: 8 - live-monitor-refresh.yml, live_spike_trading.yml, pead-shadow-collector.yml, pod-h201-forward-clock.yml, qa-market-validation.yml, sports-clv-closing-capture.yml, torontoevent-deploy-riseoftheclaw.yml, torontoevent-spike-scanner.yml
- newly pending: 1

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51683249928
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51685429027
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51682212374
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51641645660
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51683535486
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=51683249846
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51684598069
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `forward-observations-ingest.yml` owner=unassigned latest=FAILURE run=51646137257
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51683971447
- `live-cache-header-guard.yml` owner=unassigned latest= run=None
- `ops-ftp-get.yml` owner=unassigned latest=FAILURE run=51666555590
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51685448725
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-backtest-and-deploy.yml` owner=unassigned latest=FAILURE run=51680141188
- `torontoevent-deploy-competition.yml` owner=unassigned latest=IN_PROGRESS run=51680141197

## Workflow class with an unresolved mechanism (needs runner access)

- 3 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T18:13:50Z `crypto-winner-scan.yml` run 51641645660
- 2026-12-24T18:42:54Z `forward-observations-ingest.yml` run 51646137257
- 2026-12-24T21:03:17Z `ops-ftp-get.yml` run 51666555590
- 2026-12-24T21:46:51Z `db-backup-email.yml` run 51672687888
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-24T22:41:25Z `backtest-and-deploy.yml` run 51680140899
- 2026-12-24T22:41:25Z `torontoevent-backtest-and-deploy.yml` run 51680141188
- 2026-12-24T23:00:05Z `torontoevent-rapid-validation.yml` run 51682587337
- 2026-12-24T23:04:53Z `deploy-fc-api-hotfix.yml` run 51683249846
- 2026-12-24T23:06:58Z `deploy-battleground-ftp.yml` run 51683535486
- 2026-12-24T23:14:49Z `deploy-findcryptopairs-ftp.yml` run 51684598069

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `deploy-fc-api-hotfix.yml` run 51678086309 2026-12-24T22:25:54Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51679566026 2026-12-24T22:37:00Z branch=main - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51680141188 2026-12-24T22:41:25Z branch=main - class NEEDS_LOG
- `backtest-and-deploy.yml` run 51680140899 2026-12-24T22:41:25Z branch=main - class WS_CLASS
- `deploy-findcryptopairs-ftp.yml` run 51680502713 2026-12-24T22:44:06Z branch=main - class NEEDS_LOG
- `torontoevent-rapid-validation.yml` run 51682587337 2026-12-24T23:00:05Z branch=main - class WS_CLASS
- `deploy-fc-api-hotfix.yml` run 51683249846 2026-12-24T23:04:53Z branch=main - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 51683535486 2026-12-24T23:06:58Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51684598069 2026-12-24T23:14:49Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
