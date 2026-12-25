# Executive summary - full workflow coverage (2026-12-25T12:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 328; of those not green: 27
- scheduled `2hour_challenge.yml` PENDING run 51783701376 IN_PROGRESS
- scheduled `actions-failure-guardian.yml` RED run 51780631633 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 51783667610 IN_PROGRESS
- scheduled `analyst-tracker.yml` PENDING run 51784129450 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 51784097136 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 51784020599 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 51783521698 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 51783895102 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51783536205 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 51783626717 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51784172185 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 51783743455 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 51784102007 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 51783888236 PENDING
- scheduled `multi-asset-scanner.yml` PENDING run 51784102825 IN_PROGRESS
- scheduled `penny-stock-picks.yml` PENDING run 51783889451 IN_PROGRESS
- scheduled `polymarket-signals.yml` PENDING run 51783276604 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 51784084912 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 51784187858 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `self_optimizing_trading.yml` PENDING run 51784169669 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 51784108175 IN_PROGRESS
- scheduled `strategy-exploration.yml` PENDING run 51784057452 IN_PROGRESS
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 400 |
| RED | 7 |
| PENDING | 22 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **419 of 457** (green, or non-green with an established cause). Still needing a log read: **38**.

## Changes since the previous check

- new RED: 1 - actions-failure-guardian.yml
- turned GREEN: 2 - gha-log-archive.yml, sports-clv-closing-capture.yml
- newly pending: 21

## Active scheduled workflows needing attention: 26 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `actions-failure-guardian.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| PENDING | `2hour_challenge.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `analyst-tracker.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `penny-stock-picks.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `self_optimizing_trading.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `strategy-exploration.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `2hour_challenge.yml` owner=unassigned latest=IN_PROGRESS run=51783701376
- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `actions-failure-guardian.yml` owner=unassigned latest=FAILURE run=51780631633
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=51783667610
- `analyst-tracker.yml` owner=unassigned latest=IN_PROGRESS run=51784129450
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=51784097136
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=51784020599
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=51783895102
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=QUEUED run=51784230914
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51783536205
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=51783626717
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51784172185
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=51783743455
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=51784102007
- `meta-strategy.yml` owner=unassigned latest=PENDING run=51783888236
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=51784102825
- `penny-stock-picks.yml` owner=unassigned latest=IN_PROGRESS run=51783889451
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=51783276604
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=51784084912
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51784187858
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T06:39:26Z `statistical_validation.yml` run 51741132142
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-25T11:51:23Z `actions-failure-guardian.yml` run 51780631633

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-tmp-reaper.yml` run 51777486267 2026-12-25T11:24:57Z branch=main - class NEEDS_LOG
- `actions-failure-guardian.yml` run 51780631633 2026-12-25T11:51:23Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
