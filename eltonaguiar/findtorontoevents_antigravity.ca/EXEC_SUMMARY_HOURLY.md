# Executive summary - full workflow coverage (2026-12-25T13:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 292; of those not green: 12
- scheduled `2hour_challenge.yml` PENDING run 51783701376 IN_PROGRESS
- scheduled `alpha-engine-live.yml` PENDING run 51785348517 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51784020599 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `deploy-battleground-ftp.yml` CANCELLED run 51789754500 CANCELLED
- scheduled `gainer-predictor.yml` PENDING run 51790231298 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 51791556683 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51790985780 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51791237877 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51791537764 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 365 |
| RED | 4 |
| PENDING | 8 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 20 |
| NEVER RAN | 2 |
| UNREADABLE | 53 |

End-to-end reviewed: **390 of 457** (green, or non-green with an established cause). Still needing a log read: **67**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 19 - actions-failure-guardian.yml, alpha-engine-fast.yml, analyst-tracker.yml, asterdex-paper-trading.yml, claude-gainer-tracker.yml, crypto-intraday-sim.yml, deploy-findcryptopairs-ftp.yml, genome-daily-pipeline.yml
- newly pending: 4

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| PENDING | `2hour_challenge.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `deploy-battleground-ftp.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=51783701376
- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51785348517
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51784020599
- `deploy-battleground-ftp.yml` owner=unassigned latest=CANCELLED run=51789754500
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51790231298
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51790985780
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51791237877
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51791537764
- `sports-betting-refresh.yml` owner=unassigned latest=None run=None
- `sports-data-snapshots.yml` owner=unassigned latest=None run=None
- `sports-forensics-weekly.yml` owner=unassigned latest=None run=None
- `sports-prediction-market-sync.yml` owner=unassigned latest=None run=None
- `sports-smoke-and-e2e.yml` owner=unassigned latest=None run=None
- `spy-data-refresh.yml` owner=unassigned latest=None run=None
- `stale-branch-cleanup.yml` owner=unassigned latest=None run=None
- `stock-picks-writer.yml` owner=unassigned latest=None run=None
- `stocks-daily-stocksunify.yml` owner=unassigned latest=None run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: torontoevent-rapid-validation.yml, traditional-test-portfolios.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-spike-scanner.yml` run 51785884221 2026-12-25T12:34:46Z branch=main - class RESTORED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
