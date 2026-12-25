# Executive summary - full workflow coverage (2026-12-25T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 326; of those not green: 24
- scheduled `alpha-engine-fast.yml` PENDING run 51738621501 IN_PROGRESS
- scheduled `cross-db-audit.yml` PENDING run 51738714539 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 51738719260 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 51725671208 IN_PROGRESS
- scheduled `deploy-battleground-ftp.yml` RED run 51737563417 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 51738600164 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51738490554 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51738578196 IN_PROGRESS
- scheduled `gha-quality-framework.yml` RED run 51694786220 FAILURE
- scheduled `hub-sync.yml` PENDING run 51738685082 IN_PROGRESS
- scheduled `kimi-goldmine-collector.yml` PENDING run 51738773890 QUEUED
- scheduled `live_spike_trading.yml` PENDING run 51738750928 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51735667291 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 51738608547 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51738162875 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51737952413 IN_PROGRESS
- scheduled `quick-guess-ml.yml` PENDING run 51738590399 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 51738698993 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `skyrocket-detector.yml` PENDING run 51738623175 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` RED run 51738606736 FAILURE
- scheduled `statistical_validation.yml` RED run 51695814779 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` PENDING run 51737355668 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 403 |
| RED | 8 |
| PENDING | 18 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **425 of 457** (green, or non-green with an established cause). Still needing a log read: **32**.

## Changes since the previous check

- new RED: 1 - deploy-battleground-ftp.yml
- turned GREEN: 9 - ab_analysis.yml, alpha-engine-live.yml, copy-trader-intelligence.yml, deploy-fc-api-hotfix.yml, ops-ftp-get.yml, signal-integrator.yml, test-portfolios.yml, torontoevent-deploy-live-monitor.yml
- newly pending: 15

## Active scheduled workflows needing attention: 21 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `cross-db-audit.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `kimi-goldmine-collector.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quick-guess-ml.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 3 - `live_spike_trading.yml`, `sports-clv-closing-capture.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51738621501
- `cross-db-audit.yml` owner=unassigned latest=IN_PROGRESS run=51738714539
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=51738719260
- `deploy-battleground-ftp.yml` owner=unassigned latest=FAILURE run=51737563417
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=51738600164
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51738490554
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51738578196
- `hub-sync.yml` owner=unassigned latest=IN_PROGRESS run=51738685082
- `kimi-goldmine-collector.yml` owner=unassigned latest=QUEUED run=51738773890
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51738750928
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=51735667291
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51738608547
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=51738162875
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51737952413
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `quick-guess-ml.yml` owner=unassigned latest=IN_PROGRESS run=51738590399
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=51738698993
- `sec-edgar-fetch.yml` owner=unassigned latest=FAILURE run=51592214982
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=51738623175

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-24T21:54:45Z `db-sync-to-mirror.yml` run 51673757121
- 2026-12-25T00:33:43Z `gha-quality-framework.yml` run 51694786220
- 2026-12-25T00:41:38Z `statistical_validation.yml` run 51695814779
- 2026-12-25T06:12:08Z `deploy-battleground-ftp.yml` run 51737563417
- 2026-12-25T06:20:11Z `sports-clv-closing-capture.yml` run 51738606736

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `sports-clv-closing-capture.yml` run 51731928011 2026-12-25T05:27:21Z branch=main - class RECURRING_BY_DESIGN
- `sports-clv-closing-capture.yml` run 51733223066 2026-12-25T05:37:35Z branch=main - class RECURRING_BY_DESIGN
- `sports-clv-closing-capture.yml` run 51734362808 2026-12-25T05:46:46Z branch=main - class RECURRING_BY_DESIGN
- `ops-ftp-get.yml` run 51734650907 2026-12-25T05:49:09Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51735532152 2026-12-25T05:56:17Z branch=main - class RECURRING_BY_DESIGN
- `deploy-battleground-ftp.yml` run 51737563417 2026-12-25T06:12:08Z branch=main - class NEEDS_LOG
- `ops-htaccess-audit.yml` run 51737820388 2026-12-25T06:14:09Z branch=fix/lftp-ops-workflows-hosted - class NEEDS_LOG
- `deploy-fte-index.yml` run 51737821959 2026-12-25T06:14:10Z branch=fix/lftp-ops-workflows-hosted - class NEEDS_LOG
- `docroot-retire.yml` run 51737824075 2026-12-25T06:14:11Z branch=fix/lftp-ops-workflows-hosted - class NEEDS_LOG
- `workflow-lint.yml` run 51737826616 2026-12-25T06:14:12Z branch=fix/lftp-ops-workflows-hosted - class NEEDS_LOG
- `workflow-lint.yml` run 51737860384 2026-12-25T06:14:28Z branch=fix/lftp-ops-workflows-hosted - class NEEDS_LOG
- `workflow-lint.yml` run 51738039223 2026-12-25T06:15:48Z branch=fix/clv-freshness-no-event-grace - class NEEDS_LOG
- `workflow-lint.yml` run 51738096313 2026-12-25T06:16:14Z branch=fix/clv-freshness-no-event-grace - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
