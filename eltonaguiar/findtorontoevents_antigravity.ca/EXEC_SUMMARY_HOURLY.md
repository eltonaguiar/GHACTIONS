# Executive summary - full workflow coverage (2026-12-26T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 16
- scheduled `actions-failure-guardian.yml` RED run 51880040797 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51882651209 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `crypto-intraday-sim.yml` PENDING run 51882862131 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 51882643710 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51882504373 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51883071677 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51882762274 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51883288433 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51882998482 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51883098709 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51871433625 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 7 |
| PENDING | 9 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 3 |

End-to-end reviewed: **431 of 458** (green, or non-green with an established cause). Still needing a log read: **27**.

## Changes since the previous check

- new RED: 3 - actions-failure-guardian.yml, secret-rotation-check.yml, statistical_validation.yml
- turned GREEN: 7 - alpha-engine-live.yml, audit-dashboard.yml, claudes-test-portfolios.yml, copy-trader-intelligence.yml, gha-log-archive.yml, torontoevent-deploy-riseoftheclaw.yml, torontoevent-spike-scanner.yml
- newly pending: 8

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=FAILURE run=51880040797
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51882651209
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51882862131
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=51882643710
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51882504373
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51883071677
- `holdout-power-refresh.yml` owner=unassigned latest= run=None
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51882762274
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51883288433
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51882998482
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51883098709
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=51871433625
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-26T00:33:06Z `strategy-exploration.yml` run 51871433625
- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T01:51:20Z `actions-failure-guardian.yml` run 51880040797

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `actions-failure-guardian.yml` run 51876923193 2026-12-26T01:22:16Z branch=main - class NEEDS_LOG
- `torontoevent-spike-scanner.yml` run 51878319329 2026-12-26T01:35:18Z branch=main - class RESTORED
- `actions-failure-guardian.yml` run 51880040797 2026-12-26T01:51:20Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
