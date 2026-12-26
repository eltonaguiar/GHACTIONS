# Executive summary - full workflow coverage (2026-12-26T01:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 290; of those not green: 12
- scheduled `alpha-engine-live.yml` PENDING run 51872293562 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51871378118 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 51876814472 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 51874075049 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51875696116 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 51876843287 QUEUED
- scheduled `strategy-exploration.yml` RED run 51871433625 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 51880033513 IN_PROGRESS
- scheduled `torontoevent-spike-scanner.yml` RED run 51878319329 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 367 |
| RED | 5 |
| PENDING | 7 |
| SKIPPED | 1 |
| CANCELLED | 2 |
| NO MAIN RUN | 18 |
| NEVER RAN | 2 |
| UNREADABLE | 56 |

End-to-end reviewed: **392 of 458** (green, or non-green with an established cause). Still needing a log read: **66**.

## Changes since the previous check

- new RED: 2 - strategy-exploration.yml, torontoevent-spike-scanner.yml
- turned GREEN: 2 - clean-ledger-v2-rebuild.yml, torontoevent-rapid-validation.yml
- newly pending: 7

## Active scheduled workflows needing attention: 11 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51872293562
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51871378118
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51876814472
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51874075049
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51875696116
- `holdout-power-refresh.yml` owner=unassigned latest= run=None
- `queue-reaper-selftest.yml` owner=unassigned latest=None run=None
- `quick-guess-ml.yml` owner=unassigned latest=None run=None
- `rapid-validation-CLAUDECODE_Feb152026.yml` owner=unassigned latest=None run=None
- `real_2hour_challenge.yml` owner=unassigned latest=None run=None
- `realtime-challenge.yml` owner=unassigned latest=None run=None
- `recommended-portfolio.yml` owner=unassigned latest=None run=None
- `refresh-creator-updates.yml` owner=unassigned latest=None run=None
- `refresh-top-movies.yml` owner=unassigned latest=None run=None
- `regime-detector.yml` owner=unassigned latest=None run=None
- `regime-terminal.yml` owner=unassigned latest=None run=None
- `research-orchestrator.yml` owner=unassigned latest=None run=None
- `resolver-step5-6-backfill.yml` owner=unassigned latest=None run=None
- `riseoftheclaw-weekly-backtest.yml` owner=unassigned latest=None run=None
- `robust-edge-miner.yml` owner=unassigned latest=None run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-26T00:33:06Z `strategy-exploration.yml` run 51871433625
- 2026-12-26T01:35:18Z `torontoevent-spike-scanner.yml` run 51878319329

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `strategy-exploration.yml` run 51871433625 2026-12-26T00:33:06Z branch=main - class NEEDS_LOG
- `statistical_validation.yml` run 51872309194 2026-12-26T00:40:59Z branch=main - class REAL_DATA_GUARD

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
