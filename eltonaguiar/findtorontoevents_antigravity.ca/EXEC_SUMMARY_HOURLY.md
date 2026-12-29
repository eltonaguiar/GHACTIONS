# Executive summary - full workflow coverage (2026-12-29T03:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 20
- scheduled `alpha-engine-live.yml` PENDING run 52434918869 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52418507366 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52437368540 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52439937160 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52440277202 IN_PROGRESS
- scheduled `hub-sync.yml` PENDING run 52440293887 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 52440314364 IN_PROGRESS
- scheduled `ops-log-audit.yml` PENDING run 52440312806 QUEUED
- scheduled `optimize-score-thresholds.yml` PENDING run 52440306253 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52439534297 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52439378095 IN_PROGRESS
- scheduled `quick-guess-ml.yml` PENDING run 52440304674 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52440312872 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `skyrocket-detector.yml` PENDING run 52440298484 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- scheduled `swarm-sync-v2.yml` PENDING run 52440313417 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 411 |
| RED | 6 |
| PENDING | 15 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **429 of 459** (green, or non-green with an established cause). Still needing a log read: **30**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 0
- newly pending: 12

## Active scheduled workflows needing attention: 20 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `ops-log-audit.yml` | NEEDS_LOG | - |
| PENDING | `optimize-score-thresholds.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quick-guess-ml.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `swarm-sync-v2.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52434918869
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52418507366
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52437368540
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52439937160
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52440277202
- `hub-sync.yml` owner=unassigned latest=IN_PROGRESS run=52440293887
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52440314364
- `ops-log-audit.yml` owner=unassigned latest=QUEUED run=52440312806
- `optimize-score-thresholds.yml` owner=unassigned latest=IN_PROGRESS run=52440306253
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52439534297
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52439378095
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `quick-guess-ml.yml` owner=unassigned latest=IN_PROGRESS run=52440304674
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=52440312872
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=52440298484
- `swarm-sync-v2.yml` owner=unassigned latest=IN_PROGRESS run=52440313417
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-spike-scanner.yml` run 52435879981 2026-12-29T02:48:06Z branch=main - class RESTORED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
