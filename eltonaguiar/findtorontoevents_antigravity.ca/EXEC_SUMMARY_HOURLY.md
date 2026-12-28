# Executive summary - full workflow coverage (2026-12-28T07:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 22
- scheduled `alpha-engine-live.yml` PENDING run 52241921341 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 52246717282 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52246918137 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52244138479 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52246719195 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 52225732887 FAILURE
- scheduled `db-sync-to-mirror.yml` RED run 52245014031 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52246536762 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52246131818 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52247068314 QUEUED
- scheduled `master-automation-scheduler.yml` PENDING run 52246885345 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52247017422 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `quan-engine-live.yml` PENDING run 52247063276 IN_PROGRESS
- scheduled `realtime-challenge.yml` PENDING run 52247029947 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `signal-engine.yml` PENDING run 52246690499 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52247017243 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 52246316766 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 406 |
| RED | 10 |
| PENDING | 16 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **426 of 459** (green, or non-green with an established cause). Still needing a log read: **33**.

## Changes since the previous check

- new RED: 3 - db-sync-to-mirror.yml, deploy-fc-api-hotfix.yml, full-site-js-errors.yml
- turned GREEN: 8 - audit-dashboard.yml, deploy-competition-to-site.yml, luxalgo-signals.yml, meta-strategy.yml, qa-market-validation.yml, schema-drift-audit.yml, torontoevent-rapid-validation.yml, torontoevent-spike-scanner.yml
- newly pending: 16

## Active scheduled workflows needing attention: 22 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `realtime-challenge.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52241921341
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52246717282
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52246918137
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52244138479
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52246719195
- `deploy-fc-api-hotfix.yml` owner=unassigned latest=FAILURE run=52245064478
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=52246918088
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52246536762
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `full-site-js-errors.yml` owner=unassigned latest=FAILURE run=52245064902
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52246131818
- `hindsight-learner.yml` owner=unassigned latest=QUEUED run=52247068314
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52246885345
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52247017422
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52247063276
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `realtime-challenge.yml` owner=unassigned latest=IN_PROGRESS run=52247029947
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `signal-engine.yml` owner=unassigned latest=IN_PROGRESS run=52246690499

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T04:39:22Z `db-backup-email.yml` run 52225732887
- 2026-12-28T07:06:55Z `db-sync-to-mirror.yml` run 52245014031
- 2026-12-28T07:07:15Z `deploy-fc-api-hotfix.yml` run 52245064478
- 2026-12-28T07:07:15Z `full-site-js-errors.yml` run 52245064902
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-spike-scanner.yml` run 52242506648 2026-12-28T06:49:01Z branch=main - class RESTORED
- `db-sync-to-mirror.yml` run 52245014031 2026-12-28T07:06:55Z branch=main - class WS_CLASS
- `full-site-js-errors.yml` run 52245032646 2026-12-28T07:07:02Z branch=chore/runner-fetch-depth-1-20261228 - class NEEDS_LOG
- `deploy-fc-api-hotfix.yml` run 52245064478 2026-12-28T07:07:15Z branch=main - class NEEDS_LOG
- `full-site-js-errors.yml` run 52245064902 2026-12-28T07:07:15Z branch=main - class NEEDS_LOG
- `secret-rotation-check.yml` run 52246856388 2026-12-28T07:19:56Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
