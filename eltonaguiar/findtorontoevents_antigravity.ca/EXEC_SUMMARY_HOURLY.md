# Executive summary - full workflow coverage (2026-12-26T07:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 16
- scheduled `alpha-engine-live.yml` PENDING run 51909852328 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51895556342 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51912245913 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `db-sync-tmp-reaper.yml` PENDING run 51914528144 IN_PROGRESS
- scheduled `db-sync-to-mirror.yml` RED run 51913084598 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51913746245 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51914834823 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51872309194 FAILURE
- scheduled `strategy-exploration.yml` RED run 51871433625 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-goldmine-tracker.yml` RED run 51913828407 FAILURE
- scheduled `what-worked-insights.yml` CANCELLED run 51899220646 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 414 |
| RED | 10 |
| PENDING | 5 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **433 of 458** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 3 - audit-dashboard.yml, db-sync-to-mirror.yml, torontoevent-goldmine-tracker.yml
- turned GREEN: 18 - alpha-engine-fast.yml, ci-tests.yml, crypto-intraday-sim.yml, data-pipeline-test.yml, deploy-battleground-ftp.yml, deploy-findcryptopairs-ftp.yml, deploy-riseoftheclaw.yml, genome-daily-pipeline.yml
- newly pending: 4

## Active scheduled workflows needing attention: 16 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `what-worked-insights.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51909852328
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51895556342
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51912245913
- `db-sync-tmp-reaper.yml` owner=unassigned latest=IN_PROGRESS run=51914528144
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51913746245
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51914259278
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51914834823
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=51871433625
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `torontoevent-goldmine-tracker.yml` owner=unassigned latest=FAILURE run=51913828407
- `what-worked-insights.yml` owner=unassigned latest=CANCELLED run=51899220646
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-26T00:33:06Z `strategy-exploration.yml` run 51871433625
- 2026-12-26T00:40:59Z `statistical_validation.yml` run 51872309194
- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:16:53Z `audit-dashboard.yml` run 51895556342
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:05:03Z `db-sync-to-mirror.yml` run 51913084598
- 2026-12-26T07:12:02Z `torontoevent-goldmine-tracker.yml` run 51913828407
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-tmp-reaper.yml` run 51910734263 2026-12-26T06:42:14Z branch=main - class NEEDS_LOG
- `ci-tests.yml` run 51912705020 2026-12-26T07:01:25Z branch=fix/audit-postmerge-count-hybrid - class NEEDS_LOG
- `db-sync-to-mirror.yml` run 51913084598 2026-12-26T07:05:03Z branch=main - class WS_CLASS
- `torontoevent-goldmine-tracker.yml` run 51913828407 2026-12-26T07:12:02Z branch=main - class NEEDS_LOG
- `secret-rotation-check.yml` run 51914259278 2026-12-26T07:16:00Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
