# Executive summary - full workflow coverage (2026-12-30T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 464 (414 active, 50 disabled). Reviewable: 460 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 335; of those not green: 22
- scheduled `alpha-engine-fast.yml` PENDING run 52693828582 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `cross-db-audit.yml` PENDING run 52693825079 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 52693865922 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 52680296062 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52693805274 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52693637597 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52693791992 IN_PROGRESS
- scheduled `gha-job-census.yml` PENDING run 52693783829 IN_PROGRESS
- scheduled `hub-sync.yml` PENDING run 52693841742 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52693901040 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52690708342 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 52693788323 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52693263258 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52693033632 IN_PROGRESS
- scheduled `quick-guess-ml.yml` PENDING run 52693780519 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52693829845 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52471585408 FAILURE
- scheduled `skyrocket-detector.yml` PENDING run 52693810184 IN_PROGRESS
- scheduled `smart-picks-tracker.yml` RED run 52685226409 FAILURE
- scheduled `statistical_validation.yml` RED run 52648023229 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 410 |
| RED | 7 |
| PENDING | 16 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **428 of 460** (green, or non-green with an established cause). Still needing a log read: **32**.

## Changes since the previous check

- new RED: 1 - smart-picks-tracker.yml
- turned GREEN: 5 - ab_analysis.yml, copy-trader-intelligence.yml, holdout-power-refresh.yml, signal-integrator.yml, test-portfolios.yml
- newly pending: 14

## Active scheduled workflows needing attention: 21 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `cross-db-audit.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `gha-job-census.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quick-guess-ml.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52693828582
- `cross-db-audit.yml` owner=unassigned latest=IN_PROGRESS run=52693825079
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=52693865922
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52693805274
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52693637597
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52693791992
- `gha-job-census.yml` owner=unassigned latest=IN_PROGRESS run=52693783829
- `hub-sync.yml` owner=unassigned latest=IN_PROGRESS run=52693841742
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52693901040
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52690708342
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52693788323
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52693263258
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52693033632
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `quick-guess-ml.yml` owner=unassigned latest=IN_PROGRESS run=52693780519
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=52693829845
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52471585408
- `skyrocket-detector.yml` owner=unassigned latest=IN_PROGRESS run=52693810184

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-29T07:18:13Z `secret-rotation-check.yml` run 52471585408
- 2026-12-30T00:41:56Z `statistical_validation.yml` run 52648023229
- 2026-12-30T04:37:01Z `db-backup-email.yml` run 52680296062
- 2026-12-30T05:15:12Z `smart-picks-tracker.yml` run 52685226409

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
