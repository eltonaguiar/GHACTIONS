# Executive summary - full workflow coverage (2026-12-28T22:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 332; of those not green: 17
- scheduled `alpha-engine-daily-picks.yml` RED run 52397432316 FAILURE
- scheduled `alpha-engine-fast.yml` PENDING run 52396562563 IN_PROGRESS
- scheduled `alpha-gainer-capture.yml` PENDING run 52397007402 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52255538448 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `claudes-test-portfolios.yml` PENDING run 52398044899 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52396367893 IN_PROGRESS
- scheduled `gha-log-archive.yml` PENDING run 52398071045 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52397326667 IN_PROGRESS
- scheduled `live_spike_trading.yml` PENDING run 52396641833 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `pead-shadow-collector.yml` PENDING run 52396959676 IN_PROGRESS
- scheduled `pod-h201-forward-clock.yml` PENDING run 52398174131 QUEUED
- scheduled `secret-rotation-check.yml` RED run 52246856388 FAILURE
- scheduled `signal-integrator.yml` PENDING run 52398046840 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- scheduled `torontoevent-deploy-riseoftheclaw.yml` PENDING run 52398219716 QUEUED
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 414 |
| RED | 7 |
| PENDING | 11 |
| SKIPPED | 1 |
| CANCELLED | 3 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **434 of 459** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 1 - alpha-engine-daily-picks.yml
- turned GREEN: 4 - alpha-engine-live.yml, copy-trader-intelligence.yml, genome-daily-pipeline.yml, sports-clv-closing-capture.yml
- newly pending: 8

## Active scheduled workflows needing attention: 16 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `alpha-engine-daily-picks.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `claudes-test-portfolios.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `gha-log-archive.yml` | RESTORED | 43384 |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `pead-shadow-collector.yml` | NEEDS_LOG | - |
| PENDING | `pod-h201-forward-clock.yml` | NEEDS_LOG | - |
| PENDING | `signal-integrator.yml` | NEEDS_LOG | - |
| PENDING | `torontoevent-deploy-riseoftheclaw.yml` | LOW_IMPACT | 7740 |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-daily-picks.yml` owner=unassigned latest=FAILURE run=52397432316
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=52396562563
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52397007402
- `claudes-test-portfolios.yml` owner=unassigned latest=IN_PROGRESS run=52398044899
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52396367893
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52397326667
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=52396641833
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `pead-shadow-collector.yml` owner=unassigned latest=IN_PROGRESS run=52396959676
- `pod-h201-forward-clock.yml` owner=unassigned latest=QUEUED run=52398174131
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52246856388
- `signal-integrator.yml` owner=unassigned latest=IN_PROGRESS run=52398046840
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
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T07:19:56Z `secret-rotation-check.yml` run 52246856388
- 2026-12-28T08:19:45Z `auto-shutdown-monitor.yml` run 52255538448
- 2026-12-28T22:17:25Z `alpha-engine-daily-picks.yml` run 52397432316

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `alpha-engine-daily-picks.yml` run 52397432316 2026-12-28T22:17:25Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
