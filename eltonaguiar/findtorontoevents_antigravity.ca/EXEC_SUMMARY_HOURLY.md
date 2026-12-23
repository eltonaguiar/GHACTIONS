# Executive summary - full workflow coverage (2026-12-23T05:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 326; of those not green: 8
- scheduled `ab_analysis.yml` PENDING run 51255280606 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 51245545941 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51251584540 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51253920638 IN_PROGRESS
- scheduled `signal-integrator.yml` PENDING run 51255442162 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 51210797917 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 3 |
| PENDING | 4 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **432 of 443** (green, or non-green with an established cause). Still needing a log read: **11**.

## Changes since the previous check

- new RED: 1 - audit-dashboard.yml
- turned GREEN: 9 - analyst-tracker.yml, gha-queue-audit.yml, hindsight-learner.yml, live_spike_trading.yml, low-score-tracker.yml, multi-asset-scanner.yml, qa-market-validation.yml, quan-engine-live.yml
- newly pending: 3

## Active scheduled workflows needing attention: 8 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `ab_analysis.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ab_analysis.yml` owner=unassigned latest=IN_PROGRESS run=51255280606
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=51245545941
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51251584540
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51253920638
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51255442162
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml, deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-23T00:41:44Z `statistical_validation.yml` run 51210797917
- 2026-12-23T04:17:32Z `audit-dashboard.yml` run 51245545941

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
