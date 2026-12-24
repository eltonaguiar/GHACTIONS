# Executive summary - full workflow coverage (2026-12-24T21:22Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 451 (401 active, 50 disabled). Reviewable: 447 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 321; of those not green: 24
- scheduled `actions-failure-guardian.yml` PENDING run 51669234785 IN_PROGRESS
- scheduled `alpha-engine-daily-picks.yml` RED run 51451410126 FAILURE
- scheduled `alpha-engine-live.yml` PENDING run 51661298612 IN_PROGRESS
- scheduled `backtest-and-deploy.yml` PENDING run 51665714581 QUEUED
- scheduled `crypto-winner-scan.yml` RED run 51641645660 FAILURE
- scheduled `deploy-battleground-ftp.yml` PENDING run 51666963792 QUEUED
- scheduled `forward-observations-ingest.yml` RED run 51646137257 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51667492914 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51667555773 QUEUED
- scheduled `ghcopilot-paper-monitor.yml` PENDING run 51669471095 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51668473752 IN_PROGRESS
- scheduled `missed-opportunity-scan.yml` PENDING run 51669571069 IN_PROGRESS
- scheduled `picks-now-live-pnl.yml` PENDING run 51669328317 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51667331139 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `skyrocket-detector.yml` PENDING run 51667620187 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51475305554 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-backtest-and-deploy.yml` PENDING run 51669514237 PENDING
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51669265472 IN_PROGRESS
- scheduled `torontoevent-rapid-validation.yml` PENDING run 51666081624 QUEUED
- scheduled `volatile-alt-scanner.yml` PENDING run 51669715161 QUEUED
- scheduled `winner-pattern-scanner.yml` PENDING run 51669441261 IN_PROGRESS
- scheduled `zero-job-run-guard.yml` PENDING run 51669716185 QUEUED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 385 |
| RED | 6 |
| PENDING | 34 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 14 |
| NEVER RAN | 3 |

End-to-end reviewed: **407 of 447** (green, or non-green with an established cause). Still needing a log read: **40**.

## Changes since the previous check

- new RED: 1 - statistical_validation.yml
- turned GREEN: 18 - alpha-engine-fast.yml, alpha-gainer-capture.yml, analyst-tracker.yml, audit-dashboard.yml, crypto-intraday-sim.yml, crypto-test-portfolios.yml, db-sync-bidirectional.yml, deploy-health-watchdog.yml
- newly pending: 24

## Active scheduled workflows needing attention: 24 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `crypto-winner-scan.yml` | NEEDS_LOG | - |
| RED | `forward-observations-ingest.yml` | NEEDS_LOG | - |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `backtest-and-deploy.yml` | WS_CLASS | 43384 |
| PENDING | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `ghcopilot-paper-monitor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `missed-opportunity-scan.yml` | NEEDS_LOG | - |
| PENDING | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-backtest-and-deploy.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| PENDING | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `volatile-alt-scanner.yml` | NEEDS_LOG | - |
| PENDING | `winner-pattern-scanner.yml` | NEEDS_LOG | - |
| PENDING | `zero-job-run-guard.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=IN_PROGRESS run=51669234785
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=51451410126
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51661298612
- `ci-tests.yml` owner=unassigned latest=PENDING run=51669385011
- `ci.yml` owner=unassigned latest=QUEUED run=51669554892
- `conflict-marker-check.yml` owner=unassigned latest=QUEUED run=51669554868
- `crypto-winner-scan.yml` owner=unassigned latest=FAILURE run=51641645660
- `deploy-battleground-ftp.yml` owner=unassigned latest=QUEUED run=51666963792
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=QUEUED run=51665480106
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=51668469284
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `fix-survival.yml` owner=unassigned latest=QUEUED run=51669554745
- `forward-observations-ingest.yml` owner=unassigned latest=FAILURE run=51646137257
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51667492914
- `genome-daily-pipeline.yml` owner=unassigned latest=QUEUED run=51667555773
- `ghcopilot-paper-monitor.yml` owner=unassigned latest=IN_PROGRESS run=51669471095
- `guard-bare-git-add.yml` owner=unassigned latest=PENDING run=51669554910
- `guard-ops-workflows.yml` owner=unassigned latest=PENDING run=51669473801
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51668473752
- `literal-secret-ratchet.yml` owner=unassigned latest=QUEUED run=51669554983
- `live-cache-header-guard.yml` owner=unassigned latest= run=None
- `missed-opportunity-scan.yml` owner=unassigned latest=IN_PROGRESS run=51669571069
- `ops-ftp-get.yml` owner=unassigned latest=QUEUED run=51666555590

## Workflow class with an unresolved mechanism (needs runner access)

- 4 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, deploy-competition-to-site.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-23T22:17:36Z `alpha-engine-daily-picks.yml` run 51451410126
- 2026-12-24T00:41:15Z `statistical_validation.yml` run 51475305554
- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T18:13:50Z `crypto-winner-scan.yml` run 51641645660
- 2026-12-24T18:42:54Z `forward-observations-ingest.yml` run 51646137257

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `actions-failure-guardian.yml` run 51660826075 2026-12-24T20:22:39Z branch=main - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51661106417 2026-12-24T20:24:35Z branch=main - class NEEDS_LOG
- `torontoevent-deploy-competition.yml` run 51661392081 2026-12-24T20:26:33Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51662242265 2026-12-24T20:32:33Z branch=main - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51663088516 2026-12-24T20:38:32Z branch=main - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 51663236446 2026-12-24T20:39:35Z branch=main - class NEEDS_LOG
- `deploy-findcryptopairs-ftp.yml` run 51663349584 2026-12-24T20:40:23Z branch=main - class NEEDS_LOG
- `workflow-lint.yml` run 51664548388 2026-12-24T20:48:48Z branch=card/home-77-docroot-large-files - class NEEDS_LOG
- `workflow-lint.yml` run 51664555043 2026-12-24T20:48:51Z branch=card/home-77-docroot-large-files - class NEEDS_LOG
- `ci-tests.yml` run 51664555068 2026-12-24T20:48:51Z branch=card/home-77-docroot-large-files - class NEEDS_LOG
- `ci-tests.yml` run 51665161983 2026-12-24T20:53:13Z branch=fix/db-sync-fcgid-keepalive - class NEEDS_LOG
- `torontoevent-backtest-and-deploy.yml` run 51665188806 2026-12-24T20:53:24Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51665286558 2026-12-24T20:54:08Z branch=backup/backtests-50webs-offhost - class NEEDS_LOG
- `ci-tests.yml` run 51665471328 2026-12-24T20:55:28Z branch=fix/host-refusal-retry-20261224 - class NEEDS_LOG
- `ci-tests.yml` run 51665496301 2026-12-24T20:55:39Z branch=fix/watchdog-rate-block-412 - class NEEDS_LOG
- `ci-tests.yml` run 51665667040 2026-12-24T20:56:57Z branch=fix/ops-probe-names-20261224 - class NEEDS_LOG
- `ci-tests.yml` run 51665714882 2026-12-24T20:57:19Z branch=fix/atr-pick-no-fabricated-clock - class NEEDS_LOG
- `ci-tests.yml` run 51665836299 2026-12-24T20:58:14Z branch=fix/bounded-lftp-connect - class NEEDS_LOG
- `ci-tests.yml` run 51665910437 2026-12-24T20:58:48Z branch=backup/backtests-50webs-offhost - class NEEDS_LOG
- `ci-tests.yml` run 51666071423 2026-12-24T21:00:02Z branch=fix/transient-runner-cleanup-tdotevent - class NEEDS_LOG
- `ops-ftp-get.yml` run 51666307081 2026-12-24T21:01:32Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51666317066 2026-12-24T21:01:37Z branch=card/home-77-docroot-large-files - class NEEDS_LOG
- `ci-tests.yml` run 51666386835 2026-12-24T21:02:07Z branch=fix/secret-rotation-gate - class NEEDS_LOG
- `ci-tests.yml` run 51666399080 2026-12-24T21:02:12Z branch=fix/fc-diag-daily-collection - class NEEDS_LOG
- `workflow-lint.yml` run 51666591769 2026-12-24T21:03:33Z branch=fix/db-tmp-script-reaper - class NEEDS_LOG
- `secret-rotation-check.yml` run 51668114514 2026-12-24T21:14:08Z branch=verify/secret-rotation-gate - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
