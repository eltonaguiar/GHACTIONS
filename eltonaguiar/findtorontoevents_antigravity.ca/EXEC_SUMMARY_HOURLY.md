# Executive summary - full workflow coverage (2026-12-27T06:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 31
- scheduled `alpha-engine-fast.yml` PENDING run 52067932530 IN_PROGRESS
- scheduled `audit-dashboard.yml` PENDING run 52055669292 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 52067830776 IN_PROGRESS
- scheduled `continuous-improvement-monitor.yml` PENDING run 52068161665 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52068110811 IN_PROGRESS
- scheduled `data-pipeline-test.yml` PENDING run 52067967920 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 52057693852 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52067891250 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52067804282 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52067883286 IN_PROGRESS
- scheduled `incubator-strategies.yml` PENDING run 52068146763 IN_PROGRESS
- scheduled `kimi-goldmine-collector.yml` PENDING run 52068029153 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52067995304 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52068096832 PENDING
- scheduled `momentum-catcher.yml` PENDING run 52068240315 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 52067891398 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `polymarket-signals.yml` PENDING run 52067576476 IN_PROGRESS
- scheduled `prediction-market-agents.yml` PENDING run 52068259827 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52067427091 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52067944531 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `signal-engine.yml` PENDING run 52068078618 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 52067927732 IN_PROGRESS
- scheduled `smart-picks-tracker.yml` PENDING run 52068140256 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` RED run 52032346754 FAILURE
- scheduled `torontoevent-spike-scanner.yml` PENDING run 52066964684 IN_PROGRESS
- scheduled `update-creator-news.yml` RED run 52057683938 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 398 |
| RED | 9 |
| PENDING | 24 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **418 of 458** (green, or non-green with an established cause). Still needing a log read: **40**.

## Changes since the previous check

- new RED: 1 - db-backup-email.yml
- turned GREEN: 5 - ab_analysis.yml, alpha-engine-live.yml, copy-trader-intelligence.yml, holdout-power-refresh.yml, signal-integrator.yml
- newly pending: 22

## Active scheduled workflows needing attention: 29 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `picks-now-refresh.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `update-creator-news.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `audit-dashboard.yml` | NEEDS_LOG | - |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `data-pipeline-test.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `incubator-strategies.yml` | NEEDS_LOG | - |
| PENDING | `kimi-goldmine-collector.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `momentum-catcher.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `polymarket-signals.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52067932530
- `audit-dashboard.yml` owner=unassigned latest=IN_PROGRESS run=52055669292
- `continuous-improvement-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52068161665
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52068110811
- `data-pipeline-test.yml` owner=unassigned latest=IN_PROGRESS run=52067967920
- `deploy-battleground-ftp.yml` owner=unassigned latest=IN_PROGRESS run=52068156792
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52067891250
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52067804282
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52067883286
- `incubator-strategies.yml` owner=unassigned latest=IN_PROGRESS run=52068146763
- `kimi-goldmine-collector.yml` owner=unassigned latest=IN_PROGRESS run=52068029153
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52067995304
- `meta-strategy.yml` owner=unassigned latest=PENDING run=52068096832
- `momentum-catcher.yml` owner=unassigned latest=IN_PROGRESS run=52068240315
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52067891398
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `picks-now-refresh.yml` owner=unassigned latest=FAILURE run=51990274676
- `polymarket-signals.yml` owner=unassigned latest=IN_PROGRESS run=52067576476
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=52068259827
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52067427091

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T18:31:22Z `picks-now-refresh.yml` run 51990274676
- 2026-12-27T00:35:30Z `strategy-exploration.yml` run 52032346754
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750
- 2026-12-27T04:36:45Z `update-creator-news.yml` run 52057683938
- 2026-12-27T04:36:51Z `db-backup-email.yml` run 52057693852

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
