# Executive summary - full workflow coverage (2026-12-27T03:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 462 (412 active, 50 disabled). Reviewable: 458 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 16
- scheduled `alpha-engine-live.yml` PENDING run 52044580494 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51920456018 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52047389503 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51897673672 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 52049195887 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52049256913 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52049764580 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52049717074 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `picks-now-refresh.yml` RED run 51990274676 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51914259278 FAILURE
- scheduled `statistical_validation.yml` RED run 52033214750 FAILURE
- scheduled `strategy-exploration.yml` RED run 52032346754 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-spike-scanner.yml` RED run 52048536546 FAILURE
- scheduled `update-creator-news.yml` RED run 52045375050 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 414 |
| RED | 10 |
| PENDING | 6 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **433 of 458** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 2 - torontoevent-spike-scanner.yml, update-creator-news.yml
- turned GREEN: 10 - alpha-engine-fast.yml, asterdex-paper-trading.yml, ci-tests.yml, crypto-intraday-sim.yml, live_spike_trading.yml, master-automation-scheduler.yml, prediction-market-agents.yml, quan-engine-live.yml
- newly pending: 3

## Active scheduled workflows needing attention: 15 (sports excluded)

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
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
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
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52044580494
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52047389503
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52049195887
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52049256913
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52049764580
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52049717074
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `picks-now-refresh.yml` owner=unassigned latest=FAILURE run=51990274676
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51914259278
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=52032346754
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `update-creator-news.yml` owner=unassigned latest=FAILURE run=52045375050
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-26T04:36:54Z `db-backup-email.yml` run 51897673672
- 2026-12-26T07:16:00Z `secret-rotation-check.yml` run 51914259278
- 2026-12-26T08:15:22Z `auto-shutdown-monitor.yml` run 51920456018
- 2026-12-26T18:31:22Z `picks-now-refresh.yml` run 51990274676
- 2026-12-27T00:35:30Z `strategy-exploration.yml` run 52032346754
- 2026-12-27T00:43:26Z `statistical_validation.yml` run 52033214750
- 2026-12-27T02:36:59Z `update-creator-news.yml` run 52045375050
- 2026-12-27T03:07:49Z `torontoevent-spike-scanner.yml` run 52048536546

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `update-creator-news.yml` run 52045375050 2026-12-27T02:36:59Z branch=main - class NEEDS_LOG
- `torontoevent-spike-scanner.yml` run 52048536546 2026-12-27T03:07:49Z branch=main - class RESTORED

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
