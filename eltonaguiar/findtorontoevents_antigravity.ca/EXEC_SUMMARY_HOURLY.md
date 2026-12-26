# Executive summary - full workflow coverage (2026-12-26T05:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 17
- scheduled `ab_analysis.yml` PENDING run 51902214497 IN_PROGRESS
- scheduled `alpha-engine-live.yml` PENDING run 51896657108 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51895556342 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51899706404 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 51897673672 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51901165530 IN_PROGRESS
- scheduled `holdout-power-refresh.yml` PENDING run 51902188758 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51902316046 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51871433625 FAILURE
- scheduled `swarm-sync-v2.yml` PENDING run 51901255120 IN_PROGRESS
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` RED run 51900666702 FAILURE
- scheduled `what-worked-insights.yml` CANCELLED run 51899220646 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 410 |
| RED | 9 |
| PENDING | 9 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **430 of 458** (green, or non-green with an established cause). Still needing a log read: **28**.

## Changes since the previous check

- new RED: 3 - audit-dashboard.yml, deploy-findcryptopairs-ftp.yml, torontoevent-spike-scanner.yml
- turned GREEN: 6 - alpha-engine-fast.yml, db-sync-tmp-reaper.yml, hindsight-learner.yml, live_spike_trading.yml, test-portfolios.yml, torontoevent-rapid-validation.yml
- newly pending: 6

## Active scheduled workflows needing attention: 16 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `ab_analysis.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `holdout-power-refresh.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `swarm-sync-v2.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `what-worked-insights.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ab_analysis.yml` owner=unassigned latest=IN_PROGRESS run=51902214497
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51896657108
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51895556342
- `ci-tests.yml` owner=unassigned latest=PENDING run=51901807849
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51899706404
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=FAILURE run=51901585472
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51901165530
- `holdout-power-refresh.yml` owner=unassigned latest=IN_PROGRESS run=51902188758
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51902316046
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=51871433625
- `swarm-sync-v2.yml` owner=unassigned latest=IN_PROGRESS run=51901255120
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `what-worked-insights.yml` owner=unassigned latest=CANCELLED run=51899220646
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-26T00:33:06Z `strategy-exploration.yml` run 51871433625
- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:16:53Z `audit-dashboard.yml` run 51895556342
- 2026-12-26T05:05:57Z `torontoevent-spike-scanner.yml` run 51900666702
- 2026-12-26T05:14:37Z `deploy-findcryptopairs-ftp.yml` run 51901585472

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `deploy-findcryptopairs-ftp.yml` run 51901585472 2026-12-26T05:14:37Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
