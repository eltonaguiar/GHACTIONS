# Executive summary - full workflow coverage (2026-12-28T08:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 29
- scheduled `alpha-engine-fast.yml` PENDING run 52255304733 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` PENDING run 52255538448 IN_PROGRESS
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claude-gainer-tracker.yml` PENDING run 52255189744 IN_PROGRESS
- scheduled `continuous-improvement-monitor.yml` PENDING run 52255767372 QUEUED
- scheduled `crypto-intraday-sim.yml` PENDING run 52255642927 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 52225732887 FAILURE
- scheduled `deploy-riseoftheclaw.yml` PENDING run 52255273684 IN_PROGRESS
- scheduled `forex-smart-picks.yml` PENDING run 52255453119 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52255159591 IN_PROGRESS
- scheduled `incubator-strategies.yml` PENDING run 52255702337 IN_PROGRESS
- scheduled `kimi-goldmine-collector.yml` PENDING run 52255483381 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52255478775 IN_PROGRESS
- scheduled `meta-strategy.yml` PENDING run 52255638082 IN_PROGRESS
- scheduled `momentum-catcher.yml` PENDING run 52255843913 IN_PROGRESS
- scheduled `now-scanner.yml` PENDING run 52255271775 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `portfolio-tracker.yml` PENDING run 52255608257 IN_PROGRESS
- scheduled `qa-market-validation.yml` PENDING run 52254595525 IN_PROGRESS
- scheduled `regime-terminal.yml` PENDING run 52255386437 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `signal-engine.yml` PENDING run 52255605912 IN_PROGRESS
- scheduled `skyrocket-detector.yml` PENDING run 52255305512 IN_PROGRESS
- scheduled `smart-picks-tracker.yml` PENDING run 52255691275 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- scheduled `torontoevent-deploy-riseoftheclaw.yml` RED run 52251377070 FAILURE
- scheduled `torontoevent-rapid-validation.yml` RED run 52252582435 FAILURE
- scheduled `torontoevent-spike-scanner.yml` PENDING run 52253937614 IN_PROGRESS
- scheduled `tv-paper-tpsl-watchdog.yml` PENDING run 52255873188 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 401 |
| RED | 9 |
| PENDING | 22 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **425 of 459** (green, or non-green with an established cause). Still needing a log read: **34**.

## Changes since the previous check

- new RED: 2 - torontoevent-deploy-riseoftheclaw.yml, torontoevent-rapid-validation.yml
- turned GREEN: 13 - alpha-engine-live.yml, alpha-gainer-capture.yml, asterdex-paper-trading.yml, copy-trader-intelligence.yml, db-sync-to-mirror.yml, deploy-fc-api-hotfix.yml, deploy-findcryptopairs-ftp.yml, hindsight-learner.yml
- newly pending: 17

## Active scheduled workflows needing attention: 27 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |
| RED | `torontoevent-rapid-validation.yml` | WS_CLASS | 43384 |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| PENDING | `claude-gainer-tracker.yml` | FIXED | 43384 |
| PENDING | `continuous-improvement-monitor.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `deploy-riseoftheclaw.yml` | NEEDS_LOG | - |
| PENDING | `forex-smart-picks.yml` | WS_CLASS | 43384 |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `incubator-strategies.yml` | NEEDS_LOG | - |
| PENDING | `kimi-goldmine-collector.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `momentum-catcher.yml` | NEEDS_LOG | - |
| PENDING | `now-scanner.yml` | NEEDS_LOG | - |
| PENDING | `portfolio-tracker.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `regime-terminal.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `skyrocket-detector.yml` | NEEDS_LOG | - |
| PENDING | `smart-picks-tracker.yml` | NEEDS_LOG | - |
| PENDING | `tv-paper-tpsl-watchdog.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 2 - `live_spike_trading.yml`, `torontoevent-spike-scanner.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52255304733
- `continuous-improvement-monitor.yml` owner=unassigned latest=QUEUED run=52255767372
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52255642927
- `deploy-riseoftheclaw.yml` owner=unassigned latest=IN_PROGRESS run=52255273684
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `full-site-js-errors.yml` owner=unassigned latest=FAILURE run=52245064902
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52255159591
- `incubator-strategies.yml` owner=unassigned latest=IN_PROGRESS run=52255702337
- `kimi-goldmine-collector.yml` owner=unassigned latest=IN_PROGRESS run=52255483381
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52255478775
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=52255638082
- `momentum-catcher.yml` owner=unassigned latest=IN_PROGRESS run=52255843913
- `now-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52255271775
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `portfolio-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52255608257
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52254595525
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `regime-terminal.yml` owner=unassigned latest=IN_PROGRESS run=52255386437
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `signal-engine.yml` owner=unassigned latest=IN_PROGRESS run=52255605912

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: forex-smart-picks.yml, torontoevent-rapid-validation.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T04:39:22Z `db-backup-email.yml` run 52225732887
- 2026-12-28T07:07:15Z `full-site-js-errors.yml` run 52245064902
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T07:51:31Z `torontoevent-deploy-riseoftheclaw.yml` run 52251377070
- 2026-12-28T08:00:16Z `torontoevent-rapid-validation.yml` run 52252582435

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `torontoevent-deploy-riseoftheclaw.yml` run 52251377070 2026-12-28T07:51:31Z branch=main - class LOW_IMPACT

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
