# Executive summary - full workflow coverage (2026-12-25T07:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 461 (411 active, 50 disabled). Reviewable: 457 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## PRIORITY: scheduled runs on main, then gh-pages

- active workflows whose latest main run was SCHEDULED: 292; of those not green: 12
- scheduled `alpha-engine-live.yml` PENDING run 51740515351 IN_PROGRESS
- scheduled `copy-trader-intelligence.yml` PENDING run 51743404636 IN_PROGRESS
- scheduled `db-backup-email.yml` RED run 51725671208 FAILURE
- scheduled `db-sync-to-mirror.yml` RED run 51744465525 FAILURE
- scheduled `gainer-predictor.yml` PENDING run 51745416629 IN_PROGRESS
- scheduled `guard-bare-git-add.yml` PENDING run 51746557501 IN_PROGRESS
- scheduled `hindsight-learner.yml` PENDING run 51746108739 IN_PROGRESS
- scheduled `outcome-resolver.yml` PENDING run 51750099931 IN_PROGRESS
- scheduled `sec-edgar-fetch.yml` RED run 51592214982 FAILURE
- scheduled `secret-rotation-check.yml` RED run 51745997545 FAILURE
- scheduled `taste-profile-scan.yml` CANCELLED run 50577102292 CANCELLED
- scheduled `torontoevent-goldmine-tracker.yml` RED run 51745515525 FAILURE
- gh-pages: 1 workflows have runs there; not green: 

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 368 |
| RED | 8 |
| PENDING | 6 |
| SKIPPED | 1 |
| CANCELLED | 4 |
| NO MAIN RUN | 18 |
| NEVER RAN | 3 |
| UNREADABLE | 49 |

End-to-end reviewed: **389 of 457** (green, or non-green with an established cause). Still needing a log read: **68**.

## Changes since the previous check

- new RED: 3 - db-backup-email.yml, secret-rotation-check.yml, torontoevent-goldmine-tracker.yml
- turned GREEN: 17 - alpha-engine-fast.yml, cross-db-audit.yml, data-pipeline-test.yml, deploy-battleground-ftp.yml, deploy-riseoftheclaw.yml, genome-daily-pipeline.yml, gha-quality-framework.yml, hub-sync.yml
- newly pending: 5

## Active scheduled workflows needing attention: 12 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `sec-edgar-fetch.yml` | NEEDS_LOG | - |
| RED | `secret-rotation-check.yml` | NEEDS_LOG | - |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| PENDING | `alpha-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `copy-trader-intelligence.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `guard-bare-git-add.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `outcome-resolver.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_dynamic-runner-template.yml` owner=unassigned latest=FAILURE run=48568263125
- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=51740515351
- `copy-trader-intelligence.yml` owner=unassigned latest=IN_PROGRESS run=51743404636
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `docroot-retire.yml` owner=unassigned latest= run=None
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=51745416629
- `guard-bare-git-add.yml` owner=unassigned latest=IN_PROGRESS run=51746557501
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=51746108739
- `master-automation-scheduler.yml` owner=unassigned latest=None run=None
- `master-picks-health.yml` owner=unassigned latest=None run=None
- `measure-test-costs.yml` owner=unassigned latest=None run=None
- `mega-mutation-tracker.yml` owner=unassigned latest=None run=None
- `meme-scanner-v2.yml` owner=unassigned latest=None run=None
- `meme-scanner.yml` owner=unassigned latest=None run=None
- `mercury2-retrain.yml` owner=unassigned latest=None run=None
- `mercury2-scan.yml` owner=unassigned latest=None run=None
- `meta-strategy.yml` owner=unassigned latest=None run=None
- `mirror-site.yml` owner=unassigned latest=None run=None
- `missed-opportunity-scan.yml` owner=unassigned latest=None run=None
- `ml-battleground-f.yml` owner=unassigned latest=None run=None
- `ml-battleground-retrain.yml` owner=unassigned latest=None run=None
- `ml-feedback-loop.yml` owner=unassigned latest=None run=None
- `ml-feedback-retrain.yml` owner=unassigned latest=None run=None

## Workflow class with an unresolved mechanism (needs runner access)

- 1 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: db-sync-to-mirror.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-24T13:12:38Z `sec-edgar-fetch.yml` run 51592214982
- 2026-12-24T15:10:09Z `auto-shutdown-monitor.yml` run 51611760049
- 2026-12-25T04:37:03Z `db-backup-email.yml` run 51725671208
- 2026-12-25T06:39:26Z `statistical_validation.yml` run 51741132142
- 2026-12-25T07:05:10Z `db-sync-to-mirror.yml` run 51744465525
- 2026-12-25T07:13:08Z `torontoevent-goldmine-tracker.yml` run 51745515525
- 2026-12-25T07:16:44Z `secret-rotation-check.yml` run 51745997545

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `db-sync-tmp-reaper.yml` run 51740517797 2026-12-25T06:34:42Z branch=main - class NEEDS_LOG
- `sports-clv-closing-capture.yml` run 51740879333 2026-12-25T06:37:27Z branch=main - class RECURRING_BY_DESIGN
- `statistical_validation.yml` run 51741132142 2026-12-25T06:39:26Z branch=main - class REAL_DATA_GUARD
- `sports-clv-closing-capture.yml` run 51742337666 2026-12-25T06:48:42Z branch=main - class RECURRING_BY_DESIGN
- `sports-clv-closing-capture.yml` run 51743525031 2026-12-25T06:58:04Z branch=main - class RECURRING_BY_DESIGN
- `db-sync-to-mirror.yml` run 51744465525 2026-12-25T07:05:10Z branch=main - class WS_CLASS
- `torontoevent-goldmine-tracker.yml` run 51745515525 2026-12-25T07:13:08Z branch=main - class NEEDS_LOG
- `secret-rotation-check.yml` run 51745997545 2026-12-25T07:16:44Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
