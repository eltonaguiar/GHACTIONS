# Executive summary - full workflow coverage (2026-12-28T05:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 463 (413 active, 50 disabled). Reviewable: 459 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 334; of those not green: 17
- scheduled `alpha-engine-live.yml` PENDING run 52224803444 IN_PROGRESS
- scheduled `audit-dashboard.yml` RED run 52223304203 FAILURE
- scheduled `auto-shutdown-monitor.yml` RED run 52080112806 FAILURE
- scheduled `branch-large-file-dup-guard.yml` RED run 52069163562 FAILURE
- scheduled `copy-trader-intelligence.yml` PENDING run 52227817665 IN_PROGRESS
- scheduled `db-backup-email.yml` PENDING run 52225732887 IN_PROGRESS
- scheduled `gainer-predictor.yml` PENDING run 52229858550 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 52230509580 IN_PROGRESS
- scheduled `low-score-tracker.yml` PENDING run 52230854141 IN_PROGRESS
- scheduled `missed-opportunity-scan.yml` CANCELLED run 52224633112 CANCELLED
- scheduled `overnight-mutations.yml` RED run 51887016019 FAILURE
- scheduled `qa-market-validation.yml` PENDING run 52229497182 IN_PROGRESS
- scheduled `quan-engine-live.yml` PENDING run 52230511089 IN_PROGRESS
- scheduled `recommended-portfolio.yml` CANCELLED run 52226311986 CANCELLED
- scheduled `schema-drift-audit.yml` RED run 52218886922 FAILURE
- scheduled `secret-rotation-check.yml` RED run 52073756975 FAILURE
- scheduled `statistical_validation.yml` RED run 52197148389 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 413 |
| RED | 8 |
| PENDING | 8 |
| SKIPPED | 2 |
| CANCELLED | 5 |
| NO MAIN RUN | 21 |
| NEVER RAN | 2 |

End-to-end reviewed: **434 of 459** (green, or non-green with an established cause). Still needing a log read: **25**.

## Changes since the previous check

- new RED: 1 - audit-dashboard.yml
- turned GREEN: 16 - alpha-engine-fast.yml, alpha-gainer-capture.yml, analyst-tracker.yml, asterdex-paper-trading.yml, claude-gainer-tracker.yml, continuous-improvement-monitor.yml, crypto-intraday-sim.yml, deploy-findcryptopairs-ftp.yml
- newly pending: 5

## Active scheduled workflows needing attention: 17 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `audit-dashboard.yml` | NEEDS_LOG | - |
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `overnight-mutations.yml` | NEEDS_LOG | - |
| RED | `schema-drift-audit.yml` | FIXED_VERIFIED | 43384 |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `low-score-tracker.yml` | NEEDS_LOG | - |
| PENDING | `qa-market-validation.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| CANCELLED | `missed-opportunity-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `recommended-portfolio.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52224803444
- `audit-dashboard.yml` owner=unassigned latest=FAILURE run=52223304203
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=52227817665
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=52229858550
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=52230509580
- `low-score-tracker.yml` owner=unassigned latest=IN_PROGRESS run=52230854141
- `missed-opportunity-scan.yml` owner=unassigned latest=CANCELLED run=52224633112
- `overnight-mutations.yml` owner=unassigned latest=FAILURE run=51887016019
- `qa-market-validation.yml` owner=unassigned latest=IN_PROGRESS run=52229497182
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=52230511089
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `recommended-portfolio.yml` owner=unassigned latest=CANCELLED run=52226311986
- `secret-rotation-check.yml` owner=unassigned latest=FAILURE run=52073756975
- `zz-h148-probe-tmp.yml` owner=unassigned latest= run=None
- `zz-h148-probe2-tmp.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_fix_htaccess.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_ftp_list.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_http_probe.yml` owner=unassigned latest= run=None
- `zz_tmp_home113_verify.yml` owner=unassigned latest= run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: deploy-competition-to-site.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-26T02:56:29Z `overnight-mutations.yml` run 51887016019
- 2026-12-27T06:30:33Z `branch-large-file-dup-guard.yml` run 52069163562
- 2026-12-27T07:15:00Z `secret-rotation-check.yml` run 52073756975
- 2026-12-27T08:15:53Z `auto-shutdown-monitor.yml` run 52080112806
- 2026-12-28T00:44:58Z `statistical_validation.yml` run 52197148389
- 2026-12-28T03:42:59Z `schema-drift-audit.yml` run 52218886922
- 2026-12-28T04:19:37Z `audit-dashboard.yml` run 52223304203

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
