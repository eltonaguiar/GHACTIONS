# Executive summary - full workflow coverage (2026-12-28T09:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 331; of those not green: 26
- scheduled `alpha-gainer-capture.yml` PENDING run 52264883106 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52264987820 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52255873361 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52261166857 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52264710032 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 52225732887 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52264398725 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52264232203 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52264389108 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52265083855 IN_PROGRESS
- scheduled `master-automation-scheduler.yml` PENDING run 52264973431 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52264687945 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52264986984 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52263897840 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52263669247 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52265111445 IN_PROGRESS
- scheduled `realtime-challenge.yml` PENDING run 52265011444 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `signal-engine.yml` PENDING run 52264668802 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52264989876 IN_PROGRESS
- scheduled `smart-picks-tracker.yml` PENDING run 52264779515 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- scheduled `torontoevent-spike-scanner.yml` RED run 52263076322 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 404 |
| RED | 8 |
| PENDING | 20 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **424 of 459** (green, or non-green with an established cause). Still needing a log read: **35**.

## Changes since the previous check

- new RED: 2 - auto-shutdown-monitor.yml, torontoevent-spike-scanner.yml
- turned GREEN: 16 - alpha-engine-fast.yml, claude-gainer-tracker.yml, continuous-improvement-monitor.yml, forex-smart-picks.yml, full-site-js-errors.yml, incubator-strategies.yml, kimi-goldmine-collector.yml, live_spike_trading.yml
- newly pending: 13

## Active scheduled workflows needing attention: 25 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `master-automation-scheduler.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `realtime-challenge.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52264883106
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52264987820
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52255873361
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52261166857
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52264710032
- `deploy-findcryptopairs-ftp.yml` owner=unassigned latest=IN_PROGRESS run=52265081166
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52264398725
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52264232203
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52264389108
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52265083855
- `master-automation-scheduler.yml` owner=unassigned latest=IN_PROGRESS run=52264973431
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52264687945
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52264986984
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52263897840
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52263669247
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52265111445
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `realtime-challenge.yml` owner=unassigned latest=IN_PROGRESS run=52265011444

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T04:39:22Z `db-backup-email.yml` run 52225732887
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-28T09:09:00Z `torontoevent-spike-scanner.yml` run 52263076322

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-spike-scanner.yml` run 52263076322 2026-12-28T09:09:00Z branch=main - class RESTORED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
