# Executive summary - full workflow coverage (2026-12-25T17:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 330; of those not green: 11
- scheduled `alpha-engine-live.yml` PENDING run 51814408787 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 51753875730 FAILURE
- scheduled `ci-tests.yml` RED run 51813615362 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 51818080036 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51819668323 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `signal-integrator.yml` PENDING run 51821064098 IN_PROGRESS
- scheduled `sports-clv-closing-capture.yml` PENDING run 51821015043 IN_PROGRESS
- scheduled `strategy-funnel-hourly.yml` CANCELLED run 51815125454 CANCELLED
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 417 |
| RED | 6 |
| PENDING | 5 |
| SKIPPED | 1 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **436 of 457** (green, or non-green with an established cause). Still needing a log read: **21**.

## Changes since the previous check

- new RED: 1 - ci-tests.yml
- turned GREEN: 7 - alpha-engine-fast.yml, analyst-tracker.yml, audit-dashboard.yml, ema-retracement-scan.yml, live_spike_trading.yml, torontoevent-rapid-validation.yml, torontoevent-spike-scanner.yml
- newly pending: 3

## Active scheduled workflows needing attention: 10 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `ci-tests.yml` | NEEDS_LOG | - |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| CANCELLED | `strategy-funnel-hourly.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `sports-clv-closing-capture.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51814408787
- `ci-tests.yml` owner=unassigned latest=FAILURE run=51813615362
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51818080036
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51819668323
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=51745997545
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=51821064098
- `strategy-funnel-hourly.yml` owner=unassigned latest=CANCELLED run=51815125454
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T06:39:26Z `statistical_validation.yml` run 51741132142
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545
- 2026-12-25T08:17:07Z `auto-shutdown-monitor.yml` run 51753875730
- 2026-12-25T16:20:31Z `ci-tests.yml` run 51813615362

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `ci-tests.yml` run 51814444614 2026-12-25T16:27:12Z branch=fix/closed-picks-pnl-units - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
