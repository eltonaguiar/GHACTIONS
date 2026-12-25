# Executive summary - full workflow coverage (2026-12-25T19:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 288; of those not green: 9
- scheduled `alpha-engine-live.yml` PENDING run 51829250466 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `ci-tests.yml` RED run 51813615362 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51832683863 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `db-sync-tmp-reaper.yml` PENDING run 51835089210 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 51834235262 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51835695054 IN_PROGRESS
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 366 |
| RED | 6 |
| PENDING | 5 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 20 |
| NEVER RAN | 2 |
| UNREADABLE | 54 |

End-to-end reviewed: **389 of 457** (green, or non-green with an established cause). Still needing a log read: **68**.

## Changes since the previous check

- new RED: 0
- turned GREEN: 6 - alpha-engine-fast.yml, genome-daily-pipeline.yml, hindsight-learner.yml, live_spike_trading.yml, low-score-tracker.yml, ml-battleground-retrain.yml
- newly pending: 4

## Active scheduled workflows needing attention: 9 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `db-sync-tmp-reaper.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51829250466
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51813615362
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51832683863
- `db-sync-tmp-reaper.yml` owner=unassigned latest=IN_PROGRESS run=51835089210
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51834235262
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51835695054
- `stocks-daily-stocksunify.yml` owner=unassigned latest=None run=None
- `stocks-daily.yml` owner=unassigned latest=None run=None
- `stocksunify2-ledger-port.yml` owner=unassigned latest=None run=None
- `stocksunify2-pull.yml` owner=unassigned latest=None run=None
- `strategy-exploration.yml` owner=unassigned latest=None run=None
- `strategy-forward-tester.yml` owner=unassigned latest=None run=None
- `strategy-funnel-hourly.yml` owner=unassigned latest=None run=None
- `strategy-health-monitor.yml` owner=unassigned latest=None run=None
- `strategy-health-report.yml` owner=unassigned latest=None run=None
- `strategy-hub-db-publish.yml` owner=unassigned latest=None run=None
- `strategy-perf-by-class-rebuild.yml` owner=unassigned latest=None run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 2 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: torontoevent-rapid-validation.yml, traditional-test-portfolios.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T06:39:26Z `statistical_validation.yml` run 51741132142
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-25T16:20:31Z `ci-tests.yml` run 51813615362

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
