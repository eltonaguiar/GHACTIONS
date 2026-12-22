# Executive summary - full workflow coverage (2026-12-22T14:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 16
- scheduled `alpha-engine-fast.yml` PENDING run 51078947903 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 50255288947 FAILURE
- scheduled `clean-ledger-v2-rebuild.yml` RED run 51053984435 FAILURE
- scheduled `db-sync-to-mirror.yml` RED run 50996454096 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51078660109 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` CANCELLED run 51055081600 CANCELLED
- scheduled `genome-price-integrity-guard.yml` RED run 50737969527 FAILURE
- scheduled `hindsight-learner.yml` PENDING run 51079907049 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51079256412 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 51080443602 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 51078240927 IN_PROGRESS
- scheduled `quant-auditor-deep-nightly.yml` RED run 50993278174 FAILURE
- scheduled `scrape-events.yml` RED run 50977461084 FAILURE
- scheduled `statistical_validation.yml` RED run 50937291076 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `test-portfolios.yml` PENDING run 51080765089 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 403 |
| RED | 10 |
| PENDING | 7 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **428 of 443** (green, or non-green with an established cause). Still needing a log read: **15**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 5 - 2hour_challenge.yml, academic-strategies-daily.yml, alpha-engine-live.yml, copy-trader-intelligence.yml, signal-integrator.yml
- newly pending: 3

## Active scheduled workflows needing attention: 15 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `clean-ledger-v2-rebuild.yml` | WS_CLASS | 43384 |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `test-portfolios.yml` | NEEDS_LOG | - |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51078947903
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50985798525
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51078660109
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=51055081600
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51079907049
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51079256412
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51080443602
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=51078240927
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=51080765089

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: clean-ledger-v2-rebuild.yml, db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T03:48:09Z `branch-large-file-dup-guard.yml` run 50966307680
- 2026-12-22T03:48:10Z `weekly_score_quartile_spread.yml` run 50966311159
- 2026-12-22T05:03:35Z `scrape-events.yml` run 50977461084
- 2026-12-22T06:45:07Z `quant-auditor-deep-nightly.yml` run 50993278174
- 2026-12-22T07:04:45Z `db-sync-to-mirror.yml` run 50996454096
- 2026-12-22T12:10:39Z `clean-ledger-v2-rebuild.yml` run 51053984435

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
