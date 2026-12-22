# Executive summary - full workflow coverage (2026-12-22T22:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 323; of those not green: 18
- scheduled `alpha-engine-fast.yml` PENDING run 51183191461 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 51185133798 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51182958392 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 51170639441 CANCELLED
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `gha-log-archive.yml` PENDING run 51185189309 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51183276313 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51184694651 IN_PROGRESS
- scheduled `mutation-lab.yml` RED run 51176023300 FAILURE
- scheduled `pead-shadow-collector.yml` PENDING run 51183730932 IN_PROGRESS
- scheduled `pod-h201-forward-clock.yml` PENDING run 51185255906 IN_PROGRESS
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51185151526 IN_PROGRESS
- scheduled `sleeve-daily.yml` PENDING run 51185084404 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51185335607 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 398 |
| RED | 6 |
| PENDING | 15 |
| SKIPPED | 2 |
| CANCELLED | 6 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **421 of 443** (green, or non-green with an established cause). Still needing a log read: **22**.

## Changes since the previous check

- new RED: 1 - mutation-lab.yml
- turned GREEN: 3 - hindsight-learner.yml, qa-market-validation.yml, quant-auditor-deep-nightly.yml
- newly pending: 10

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `mutation-lab.yml` | NEEDS_LOG | - |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `pead-shadow-collector.yml` | NEEDS_LOG | - |
| PENDING | `pod-h201-forward-clock.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `sleeve-daily.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51183191461
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51185133798
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51182958392
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=51170639441
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51183276313
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51184694651
- `mutation-lab.yml` owner=unassigned latest=FAILURE run=51176023300
- `pead-shadow-collector.yml` owner=unassigned latest=IN_PROGRESS run=51183730932
- `pod-h201-forward-clock.yml` owner=unassigned latest=IN_PROGRESS run=51185255906
- `protected-path-guard.yml` owner=unassigned latest=IN_PROGRESS run=51185231759
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `schedule-guard-gate.yml` owner=unassigned latest=IN_PROGRESS run=51185231883
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51185151526
- `sleeve-daily.yml` owner=unassigned latest=IN_PROGRESS run=51185084404
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `workflow-lint.yml` owner=unassigned latest=IN_PROGRESS run=51185231774
- `workflow-pythonpath-guard.yml` owner=unassigned latest=IN_PROGRESS run=51185231791

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-22T21:35:52Z `mutation-lab.yml` run 51176023300

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `masking-policy-lint.yml` run 51175212114 2026-12-22T21:31:59Z branch=fix/remove-windows-runners-quant-auditor - class BY_DESIGN_IDLE
- `mutation-lab.yml` run 51176023300 2026-12-22T21:35:52Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
