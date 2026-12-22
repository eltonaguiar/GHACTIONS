# Executive summary - full workflow coverage (2026-12-22T20:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 326; of those not green: 16
- scheduled `alpha-engine-fast.yml` PENDING run 51158553771 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51159157029 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51008803307 FAILURE
- scheduled `ci-tests.yml` PENDING run 51160286012 IN_PROGRESS
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51132116230 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51158298298 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 51133096599 CANCELLED
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `live_spike_trading.yml` PENDING run 51158691045 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51159586562 IN_PROGRESS
- scheduled `quant-auditor-deep-nightly.yml` RED run 50993278174 FAILURE
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51160550869 QUEUED
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` RED run 51157239802 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 404 |
| RED | 8 |
| PENDING | 7 |
| SKIPPED | 2 |
| CANCELLED | 6 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **428 of 443** (green, or non-green with an established cause). Still needing a log read: **15**.

## Changes since the previous check

- new RED: 1 - torontoevent-spike-scanner.yml
- turned GREEN: 5 - alpha-engine-live.yml, copy-trader-intelligence.yml, qa-market-validation.yml, sports-clv-closing-capture.yml, test-portfolios.yml
- newly pending: 5

## Active scheduled workflows needing attention: 14 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `ci-tests.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51158553771
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51159157029
- `ci-tests.yml` owner=unassigned latest=IN_PROGRESS run=51160286012
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51158298298
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=51133096599
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51158691045
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51159586562
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-integrator.yml` owner=unassigned latest=QUEUED run=51160550869
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T06:45:07Z `quant-auditor-deep-nightly.yml` run 50993278174
- 2026-12-22T08:17:04Z `auto-shutdown-monitor.yml` run 51008803307
- 2026-12-22T18:09:12Z `clean-ledger-v2-rebuild.yml` run 51132116230
- 2026-12-22T20:06:21Z `torontoevent-spike-scanner.yml` run 51157239802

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
