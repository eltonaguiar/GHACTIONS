# Executive summary - full workflow coverage (2026-12-25T01:25Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 455 (405 active, 50 disabled). Reviewable: 451 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 294; of those not green: 16
- scheduled `actions-failure-guardian.yml` PENDING run 51701130983 IN_PROGRESS
- scheduled `alpha-engine-live.yml` PENDING run 51695797272 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51694661574 IN_PROGRESS
- scheduled `copy-trader-forward-test.yml` PENDING run 51703364535 IN_PROGRESS
- scheduled `db-sync-tmp-reaper.yml` RED run 51704116758 FAILURE
- scheduled `deploy-battleground-ftp.yml` RED run 51699165212 FAILURE
- scheduled `gha-quality-framework.yml` RED run 51694786220 FAILURE
- scheduled `mercury2-scan.yml` PENDING run 51704289577 IN_PROGRESS
- scheduled `outcome-resolver.yml` PENDING run 51704376916 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51704230792 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `smart-picks-tracker.yml` RED run 51700178621 FAILURE
- scheduled `statistical_validation.yml` RED run 51695814779 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-rapid-validation.yml` RED run 51698191669 FAILURE
- scheduled `torontoevent-spike-scanner.yml` PENDING run 51702765282 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 364 |
| RED | 13 |
| PENDING | 13 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 14 |
| NEVER RAN | 3 |
| UNREADABLE | 39 |

End-to-end reviewed: **393 of 451** (green, or non-green with an established cause). Still needing a log read: **58**.

## Changes since the previous check

- new RED: 2 - gha-quality-framework.yml, smart-picks-tracker.yml
- turned GREEN: 3 - crypto-winner-scan.yml, forward-observations-ingest.yml, meta-strategy.yml
- newly pending: 12

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-forward-test.yml` | NEEDS_LOG | - |
| PENDING | `mercury2-scan.yml` | NEEDS_LOG | - |
| PENDING | `outcome-resolver.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=IN_PROGRESS run=51701130983
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51695797272
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51694661574
- `audit-drift-telemetry.yml` owner=unassigned latest=None run=None
- `audit-frontend-manifest.yml` owner=unassigned latest=None run=None
- `audit-hourly-update.yml` owner=unassigned latest=None run=None
- `audit-impact-tracker.yml` owner=unassigned latest=None run=None
- `audit3-denylist-watchdog.yml` owner=unassigned latest=None run=None
- `audit3-evidence.yml` owner=unassigned latest=None run=None
- `audit3-health.yml` owner=unassigned latest=None run=None
- `audit3-ledger.yml` owner=unassigned latest=None run=None
- `audit4-page.yml` owner=unassigned latest=None run=None
- `auto-retire-daily.yml` owner=unassigned latest=None run=None
- `automated-reporting.yml` owner=unassigned latest=None run=None
- `autonomous_trading.yml` owner=unassigned latest=None run=None
- `baby-strat-forward-paper.yml` owner=unassigned latest=None run=None
- `backfill-features.yml` owner=unassigned latest=None run=None
- `backtest-trades-import.yml` owner=unassigned latest=None run=None
- `backup-verify.yml` owner=unassigned latest=None run=None
- `battleground-mass-backtest-part2.yml` owner=unassigned latest=None run=None
- `battleground-mass-backtest.yml` owner=unassigned latest=None run=None
- `benchmark-comparison.yml` owner=unassigned latest=None run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 5 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, buy-now-analysis.yml, clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T21:03:17Z `ops-ftp-get.yml` run 51666555590
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-24T22:41:25Z `torontoevent-backtest-and-deploy.yml` run 51680141188
- 2026-12-24T23:04:53Z `deploy-fc-api-hotfix.yml` run 51683249846
- 2026-12-25T00:33:43Z `gha-quality-framework.yml` run 51694786220
- 2026-12-25T00:41:38Z `statistical_validation.yml` run 51695814779
- 2026-12-25T01:00:10Z `torontoevent-rapid-validation.yml` run 51698191669
- 2026-12-25T01:07:34Z `deploy-battleground-ftp.yml` run 51699165212
- 2026-12-25T01:15:17Z `smart-picks-tracker.yml` run 51700178621
- 2026-12-25T01:43:57Z `deploy-findcryptopairs-ftp.yml` run 51703864593
- 2026-12-25T01:45:55Z `db-sync-tmp-reaper.yml` run 51704116758

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-tmp-reaper.yml` run 51693997907 2026-12-25T00:27:45Z branch=main - class NEEDS_LOG
- `deploy-battleground-ftp.yml` run 51694645068 2026-12-25T00:32:38Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51694718185 2026-12-25T00:33:12Z branch=main - class NEEDS_LOG
- `gha-quality-framework.yml` run 51694786220 2026-12-25T00:33:43Z branch=main - class FIXED_MERGED
- `deploy-findcryptopairs-ftp.yml` run 51695627848 2026-12-25T00:40:14Z branch=main - class NEEDS_LOG
- `torontoevent-spike-scanner.yml` run 51696197922 2026-12-25T00:44:34Z branch=main - class RESTORED
- `db-sync-tmp-reaper.yml` run 51696487381 2026-12-25T00:46:43Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51697081340 2026-12-25T00:51:18Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51697717648 2026-12-25T00:56:16Z branch=main - class NEEDS_LOG
- `db-sync-tmp-reaper.yml` run 51699742074 2026-12-25T01:12:01Z branch=main - class NEEDS_LOG
- `smart-picks-tracker.yml` run 51700178621 2026-12-25T01:15:17Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
