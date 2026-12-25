# Executive summary - full workflow coverage (2026-12-25T00:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 455 (405 active, 50 disabled). Reviewable: 451 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 321; of those not green: 10
- scheduled `clean-ledger-v2-rebuild.yml` PENDING run 51692913474 IN_PROGRESS
- scheduled `crypto-winner-scan.yml` RED run 51641645660 FAILURE
- scheduled `db-sync-tmp-reaper.yml` RED run 51689738026 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51692689185 FAILURE
- scheduled `forward-observations-ingest.yml` RED run 51646137257 FAILURE
- scheduled `meta-strategy.yml` PENDING run 51690130065 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-rapid-validation.yml` RED run 51690401261 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 409 |
| RED | 16 |
| PENDING | 2 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 4 |

End-to-end reviewed: **431 of 451** (green, or non-green with an established cause). Still needing a log read: **20**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 6 - ci-tests.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, gainer-predictor.yml, gha-log-archive.yml, signal-integrator.yml
- newly pending: 2

## Active scheduled workflows needing attention: 10 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51641645660
- `db-sync-tmp-reaper.yml` owner=unassigned latest=FAILURE run=51689738026
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51692689185
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=51683249846
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51687883812
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `forward-observations-ingest.yml` owner=unassigned latest=FAILURE run=51646137257
- `live-cache-header-guard.yml` owner=unassigned latest= run=None
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=51690130065
- `ops-ftp-get.yml` owner=unassigned latest=FAILURE run=51666555590
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-backtest-and-deploy.yml` owner=unassigned latest=FAILURE run=51680141188
- `torontoevent-deploy-competition.yml` owner=unassigned latest=CANCELLED run=51685848379

## Workflow class with an unresolved mechanism (needs runner access)

- 4 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml, torontoevent-rapid-validation.yml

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
- 2026-12-24T23:04:53Z `deploy-fc-api-hotfix.yml` run 51683249846
- 2026-12-24T23:40:01Z `deploy-findcryptopairs-ftp.yml` run 51687883812
- 2026-12-24T23:54:38Z `db-sync-tmp-reaper.yml` run 51689738026
- 2026-12-25T00:00:09Z `torontoevent-rapid-validation.yml` run 51690401261
- 2026-12-25T00:17:32Z `deploy-battleground-ftp.yml` run 51692689185

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `masking-policy-lint.yml` run 51686786391 2026-12-24T23:31:28Z branch=fix/db-tmp-script-reaper - class BY_DESIGN_IDLE
- `ci-tests.yml` run 51686786295 2026-12-24T23:31:28Z branch=fix/db-tmp-script-reaper - class NEEDS_LOG
- `ci-tests.yml` run 51687309419 2026-12-24T23:35:25Z branch=fix/db-tmp-script-reaper - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51687883812 2026-12-24T23:40:01Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51688589372 2026-12-24T23:45:29Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51689738026 2026-12-24T23:54:38Z branch=main - class NEEDS_LOG
- `torontoevent-rapid-validation.yml` run 51690401261 2026-12-25T00:00:09Z branch=main - class WS_CLASS
- `deploy-battleground-ftp.yml` run 51692689185 2026-12-25T00:17:32Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
