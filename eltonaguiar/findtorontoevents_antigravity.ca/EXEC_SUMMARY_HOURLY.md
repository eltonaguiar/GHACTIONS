# Executive summary - full workflow coverage (2026-12-28T03:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 333; of those not green: 17
- scheduled `alpha-gainer-capture.yml` PENDING run 52215942725 IN_PROGRESS
- scheduled `asterdex-paper-trading.yml` PENDING run 52216089358 IN_PROGRESS
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52213168124 IN_PROGRESS
- scheduled `crypto-intraday-sim.yml` PENDING run 52215876843 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52215519758 IN_PROGRESS
- scheduled `genome-daily-pipeline.yml` PENDING run 52215595101 IN_PROGRESS
- scheduled `ghcopilot-paper-monitor.yml` RED run 52209733168 FAILURE
- scheduled `hindsight-learner.yml` PENDING run 52216122616 IN_PROGRESS
- scheduled `multi-asset-scanner.yml` PENDING run 52216088479 IN_PROGRESS
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `quan-engine-live.yml` PENDING run 52216153305 IN_PROGRESS
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `signal-engine.yml` PENDING run 52215846089 IN_PROGRESS
- scheduled `signal-quality-monitor.yml` PENDING run 52216104296 IN_PROGRESS
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 7 |
| PENDING | 11 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **431 of 459** (green, or non-green with an established cause). Still needing a log read: **28**.

## Changes since the previous check

- new RED: 1 - ghcopilot-paper-monitor.yml
- turned GREEN: 17 - alpha-engine-fast.yml, audit-dashboard.yml, continuous-improvement-monitor.yml, deploy-battleground-ftp.yml, deploy-riseoftheclaw.yml, dynamic-universe.yml, kimi-goldmine-collector.yml, live_spike_trading.yml
- newly pending: 4

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `ghcopilot-paper-monitor.yml` | NEEDS_LOG | - |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-gainer-capture.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-engine.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-gainer-capture.yml` owner=unassigned latest=IN_PROGRESS run=52215942725
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=52216089358
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52213168124
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=52215876843
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52215519758
- `genome-daily-pipeline.yml` owner=unassigned latest=IN_PROGRESS run=52215595101
- `ghcopilot-paper-monitor.yml` owner=unassigned latest=FAILURE run=52209733168
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52216122616
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=52216088479
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52216153305
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975
- `signal-engine.yml` owner=unassigned latest=IN_PROGRESS run=52215846089
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=52216104296
- `torontoevent-deploy-competition.yml` owner=unassigned latest=CANCELLED run=52209743847
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 0 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: 

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T02:28:32Z `ghcopilot-paper-monitor.yml` run 52209733168

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `ghcopilot-paper-monitor.yml` run 52209733168 2026-12-28T02:28:32Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
