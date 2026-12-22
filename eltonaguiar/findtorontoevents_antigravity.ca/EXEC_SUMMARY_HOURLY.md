# Executive summary - full workflow coverage (2026-12-22T02:21Z) - newest run per workflow: what is red NOW

Source: eltonaguiar/findtorontoevents_antigravity.ca, every API workflow entry: 447 (397 active, 50 disabled). Reviewable: 443 (4 GitHub system workflows excluded). Sweep: every latest-main run, counts sampled.

## Coverage

| verdict | workflows |
|---|---|
| GREEN | 385 |
| RED | 19 |
| PENDING | 11 |
| SKIPPED | 2 |
| CANCELLED | 10 |
| NO MAIN RUN | 14 |
| NEVER RAN | 2 |

End-to-end reviewed: **416 of 443** (green, or non-green with an established cause). Still needing a log read: **27**.

## Changes since the previous check

- new RED: 6 - backfill.yml, gha-quality-framework.yml, qa-market-validation.yml, statistical_validation.yml, strategy-exploration.yml, torontoevent-goldmine-tracker.yml
- turned GREEN: 10 - ci.yml, claude-gainer-tracker.yml, copy-trader-intelligence.yml, cross-aggregator.yml, dna_strategy_pipeline.yml, goldmine-tracker.yml, kimi-feb172026-live.yml, protected-path-guard.yml
- newly pending: 10

## Active scheduled workflows needing attention: 35 (sports excluded)

| verdict | workflow | class | owner |
|---|---|---|---|
| RED | `auto-shutdown-monitor.yml` | GUARD_OK | none |
| RED | `backfill.yml` | DEFECT_OPEN | omp |
| RED | `backtest-and-deploy.yml` | WS_CLASS | 43384 |
| RED | `branch-large-file-dup-guard.yml` | DEFECT | omp |
| RED | `db-backup-email.yml` | NEEDS_SECRET | user (secret only they can supply) |
| RED | `db-sync-to-mirror.yml` | WS_CLASS | 43384 |
| RED | `fetch-movies-v3.yml` | WS_CLASS | 43384 |
| RED | `forex-smart-picks.yml` | WS_CLASS | 43384 |
| RED | `genome-price-integrity-guard.yml` | GUARD_OK | none |
| RED | `gha-quality-framework.yml` | FIXED_MERGED | 43384 |
| RED | `mysql-stale-picks-resolver.yml` | OWNER_DECISION | user |
| RED | `qa-market-validation.yml` | NEEDS_LOG | - |
| RED | `quant-auditor-deep-nightly.yml` | FIXED_MERGED | 43384 |
| RED | `scrape-events.yml` | FIXED | 7740 |
| RED | `statistical_validation.yml` | REAL_DATA_GUARD | elton-decision |
| RED | `strategy-exploration.yml` | NEEDS_LOG | - |
| RED | `torontoevent-goldmine-tracker.yml` | NEEDS_LOG | - |
| RED | `weekly_score_quartile_spread.yml` | GUARD_OK | none |
| PENDING | `alpha-engine-fast.yml` | NEEDS_LOG | - |
| PENDING | `asterdex-paper-trading.yml` | NEEDS_LOG | - |
| PENDING | `crypto-intraday-sim.yml` | NEEDS_LOG | - |
| PENDING | `gainer-predictor.yml` | NEEDS_LOG | - |
| PENDING | `hindsight-learner.yml` | NEEDS_LOG | - |
| PENDING | `meta-strategy.yml` | NEEDS_LOG | - |
| PENDING | `multi-asset-scanner.yml` | NEEDS_LOG | - |
| PENDING | `prediction-market-agents.yml` | NEEDS_LOG | - |
| PENDING | `quan-engine-live.yml` | NEEDS_LOG | - |
| PENDING | `signal-quality-monitor.yml` | NEEDS_LOG | - |
| CANCELLED | `automated-reporting.yml` | NEEDS_LOG | - |
| CANCELLED | `genome-daily-pipeline.yml` | NEEDS_LOG | - |
| CANCELLED | `penny-stock-picks.yml` | NEEDS_LOG | - |
| CANCELLED | `picks-now-live-pnl.yml` | NEEDS_LOG | - |
| CANCELLED | `smart-money-tracker.yml` | NEEDS_LOG | - |
| CANCELLED | `taste-profile-scan.yml` | NEEDS_LOG | - |
| CANCELLED | `worldclass-intelligence.yml` | NEEDS_LOG | - |

Parked (sports bet workflows, lowest priority): 1 - `live_spike_trading.yml`

## Fix queue (PR opened, waiting on next run after merge)

- empty

## No main run, unexercised (needs a user decision to dispatch or retire): 0

- none

## Still needs a log read (owner, then what to read)

- `_schedule-fields.yml` owner=unassigned latest= run=None
- `ai-tournament-pipeline.yml` owner=unassigned latest=SKIPPED run=48101686557
- `alpha-engine-fast.yml` owner=unassigned latest=IN_PROGRESS run=50952409358
- `asterdex-paper-trading.yml` owner=unassigned latest=IN_PROGRESS run=50952909990
- `automated-reporting.yml` owner=unassigned latest=CANCELLED run=50772420241
- `crypto-intraday-sim.yml` owner=unassigned latest=IN_PROGRESS run=50952776470
- `deploy-fte-index.yml` owner=unassigned latest=SKIPPED run=50780979849
- `discord-bot.yml` owner=unassigned latest=CANCELLED run=48197059481
- `gainer-predictor.yml` owner=unassigned latest=IN_PROGRESS run=50952176343
- `genome-daily-pipeline.yml` owner=unassigned latest=CANCELLED run=50935468631
- `hindsight-learner.yml` owner=unassigned latest=IN_PROGRESS run=50953127352
- `live_spike_trading.yml` owner=unassigned latest=IN_PROGRESS run=50952598869
- `meta-strategy.yml` owner=unassigned latest=IN_PROGRESS run=50952657680
- `multi-asset-scanner.yml` owner=unassigned latest=IN_PROGRESS run=50952968444
- `penny-stock-picks.yml` owner=unassigned latest=CANCELLED run=50799117762
- `picks-now-live-pnl.yml` owner=unassigned latest=CANCELLED run=50944215082
- `prediction-market-agents.yml` owner=unassigned latest=IN_PROGRESS run=50952889526
- `qa-market-validation.yml` owner=unassigned latest=FAILURE run=50951719820
- `quan-engine-live.yml` owner=unassigned latest=IN_PROGRESS run=50953139183
- `queue-reaper-selftest.yml` owner=unassigned latest=CANCELLED run=47993546618
- `real_2hour_challenge.yml` owner=unassigned latest=CANCELLED run=48223425766
- `signal-quality-monitor.yml` owner=unassigned latest=IN_PROGRESS run=50952969187
- `smart-money-tracker.yml` owner=unassigned latest=CANCELLED run=50789563491
- `strategy-exploration.yml` owner=unassigned latest=FAILURE run=50936082899
- `taste-profile-scan.yml` owner=unassigned latest=CANCELLED run=50577102292

## Workflow class with an unresolved mechanism (needs runner access)

- 4 workflows: incomplete tree on a reused gx10 workspace; cause not established. Members: backtest-and-deploy.yml, db-sync-to-mirror.yml, fetch-movies-v3.yml, forex-smart-picks.yml

## Post-fix failures (newest run after the last fix, RED):

- 2026-12-22T00:46:24Z `backfill.yml` run 50938264398
- 2026-12-22T00:51:09Z `torontoevent-goldmine-tracker.yml` run 50939013111
- 2026-12-22T02:12:25Z `qa-market-validation.yml` run 50951719820

## All failures in the window (every failed run since the previous summary, even if a later success replaced it):

- `schema-drift-audit.yml` run 50933206779 2026-12-22T00:15:39Z branch=main - class FIXED_VERIFIED
- `gha-quality-framework.yml` run 50936063037 2026-12-22T00:32:54Z branch=main - class FIXED_MERGED
- `strategy-exploration.yml` run 50936082899 2026-12-22T00:33:01Z branch=main - class NEEDS_LOG
- `statistical_validation.yml` run 50937291076 2026-12-22T00:40:26Z branch=main - class REAL_DATA_GUARD
- `backfill.yml` run 50938264398 2026-12-22T00:46:24Z branch=main - class DEFECT_OPEN
- `torontoevent-goldmine-tracker.yml` run 50939013111 2026-12-22T00:51:09Z branch=main - class NEEDS_LOG

## Merged fixes - is the change still in the file on main? (blob sha, no REST cost):

- none listed as fixed

## Ownership

- omp: this summary, sheet + GHACTIONS tracking, capacity analysis.
- 43384 (GitHub Actions review seat): all three workflow thirds done; WS_CLASS investigation.
- 7740: reconciliation of its sample against the verdicts; DNA Strategy Pipeline cancellations.
- 18140: trading strategy prompts.
- user: runner access or an idle window; dispatch of never-run workflows; sports CLV priority.
