# Executive summary - full workflow coverage (2026-12-28T11:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 14
- scheduled `alpha-engine-live.yml` PENDING run 52275513387 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52280374158 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 52225732887 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52282662276 IN_PROGRESS
- scheduled `gha-skipped-run-gate.yml` CANCELLED run 52275355445 CANCELLED
- scheduled `hindsight-learner.yml` PENDING run 52283576225 IN_PROGRESS
- scheduled `outcome-resolver.yml` CANCELLED run 52279036793 CANCELLED
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52284385168 IN_PROGRESS
- scheduled `signal_tracking.yml` CANCELLED run 52277482810 CANCELLED
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 417 |
| RED | 7 |
| PENDING | 5 |
| SKIPPED | 1 |
| CANCELLED | 6 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **436 of 459** (green, or non-green with an established cause). Still needing a log read: **23**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 3 - alpha-engine-fast.yml, live_spike_trading.yml, torontoevent-spike-scanner.yml
- newly pending: 4

## Active scheduled workflows needing attention: 14 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `gha-skipped-run-gate.yml` | NEEDS_LOG | - |
| CANCELLED | `outcome-resolver.yml` | NEEDS_LOG | - |
| CANCELLED | `signal_tracking.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52275513387
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52280374158
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52282662276
- `gha-skipped-run-gate.yml` owner=unassigned latest=CANCELLED run=52275355445
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52283576225
- `outcome-resolver.yml` owner=unassigned latest=CANCELLED run=52279036793
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52284385168
- `signal_tracking.yml` owner=unassigned latest=CANCELLED run=52277482810
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T04:39:22Z `db-backup-email.yml` run 52225732887
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- none

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
