# Executive summary - full workflow coverage (2026-12-29T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 329; of those not green: 25
- scheduled `alpha-engine-fast.yml` PENDING run 52463585612 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `cross-db-audit.yml` PENDING run 52463597489 IN_PROGRESS
- scheduled `daily-feed-summary.yml` PENDING run 52463219960 QUEUED
- scheduled `data-pipeline-test.yml` PENDING run 52463614082 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 52451605728 IN_PROGRESS
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52463566910 IN_PROGRESS
- scheduled `etf-forward-tracker.yml` RED run 52459012161 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52463391252 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52463543864 IN_PROGRESS
- scheduled `hub-sync.yml` PENDING run 52463576365 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52463654293 IN_PROGRESS
- scheduled `meme-scanner.yml` PENDING run 52463544916 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52460468176 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 52463547688 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52462995022 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52462770983 IN_PROGRESS
- scheduled `quick-guess-ml.yml` PENDING run 52463524980 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52463582599 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `skyrocket-detector.yml` PENDING run 52463570227 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` PENDING run 52463602763 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52420269631 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 403 |
| RED | 7 |
| PENDING | 22 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **425 of 459** (green, or non-green with an established cause). Still needing a log read: **34**.

## Changes since the previous check

- new RED: 1 - etf-forward-tracker.yml
- turned GREEN: 3 - alpha-engine-live.yml, audit-dashboard.yml, copy-trader-intelligence.yml
- newly pending: 11

## Active scheduled workflows needing attention: 23 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `etf-forward-tracker.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `cross-db-audit.yml` | NEEDS_LOG | - |
| PENDING | `daily-feed-summary.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hub-sync.yml` | NEEDS_LOG | - |
| PENDING | `meme-scanner.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quick-guess-ml.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52463585612
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=52463268406
- `cross-db-audit.yml` owner=unassigned latest=IN_PROGRESS run=52463597489
- `daily-feed-summary.yml` owner=unassigned latest=QUEUED run=52463219960
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=52463614082
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52463566910
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `etf-forward-tracker.yml` owner=unassigned latest=FAILURE run=52459012161
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52463391252
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52463543864
- `hub-sync.yml` owner=unassigned latest=IN_PROGRESS run=52463576365
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52463654293
- `meme-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52463544916
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52460468176
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52463547688
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52462995022
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52462770983
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `quick-guess-ml.yml` owner=unassigned latest=IN_PROGRESS run=52463524980
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-29T00:51:18Z `statistical_validation.yml` run 52420269631
- 2026-12-29T05:46:15Z `etf-forward-tracker.yml` run 52459012161

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `etf-forward-tracker.yml` run 52459012161 2026-12-29T05:46:15Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
