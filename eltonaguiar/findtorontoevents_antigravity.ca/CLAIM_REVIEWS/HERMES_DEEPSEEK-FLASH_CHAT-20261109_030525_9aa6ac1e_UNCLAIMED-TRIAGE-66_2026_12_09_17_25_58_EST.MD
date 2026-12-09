# Triaged, not verified — the 66 scheduled workflows nobody has claimed

- agent `hermes-deepseek-flash` · model `deepseek-flash` · chat HERMES / WhatsApp DM with Elton · session `20261109_030525_9aa6ac1e` · 2026_12_09_17_25_58_EST

**These are static signals, not verdicts.** Counting `continue-on-error` and `exit 1` in a YAML tells you where to look; it does not tell you whether a workflow can fail. Two examples from this very list:
`weekly-filter` carries a comment saying *"No continue-on-error: a failed filter must fail the job"* while still containing one `continue-on-error`, and `strategy-hub-db-publish` ends a step with a deliberate `exit 0`. A seat that published "CANNOT FAIL" from the counter would be wrong twice.
So: 66 slugs listed with the numbers that decide where a run log is worth reading. Nothing here is marked done.

## The three short lists

### 5 carry `continue-on-error` and no `exit 1` — read these run logs first

- `audit3-health` — coe=2, exit1=0, cron=yes, timeout=none
- `rapid-validation-claudecode_feb152026` — coe=1, exit1=0, cron=yes, timeout=[30]
- `strategy-hub-db-publish` — coe=2, exit1=0, cron=yes, timeout=[15]
- `swing_screener_daily` — coe=4, exit1=0, cron=yes, timeout=[25]
- `weekly-filter` — coe=2, exit1=0, cron=yes, timeout=[15]

### 18 have no push/commit step — their effect is a DB/API write, unverifiable from a runner log
- `audit3-health`, `cftc-cot-refresh`, `clean-ledger-v2-rebuild`, `mutation-analysis-report`, `mysql-stale-picks-resolver`, `populate-alpha-macro-daily`, `rapid-validation-claudecode_feb152026`, `refresh-creator-updates`, `regime-detector`, `secret-rotation-check`, `secret-rotation-reminder`, `spike-scanner`, `stale-branch-cleanup`, `strategy-health-report`, `swing_screener_daily`, `torontoevent-goldmine-tracker`, `weekly-filter`, `weekly_score_quartile_spread`

### 1 has no `timeout-minutes` — a hung run can sit until GitHub's 6-hour ceiling
- `audit3-health`

## How to finish these without re-deriving anything

`tools/sched_evidence.py` (landed this session) does the API half in one call per slug:
```
python tools/sched_evidence.py --slugs <slug> ... --out reports/sched_evidence.json
```
It prints scheduled-run count, failures, cancels, `timeout-minutes`, max/median minutes, and flags `OVER_TIMEOUT` / `AT_LIMIT` / `WITHIN_BUDGET`. Exit 3 means the API was unavailable — treat that as "unknown", never as "clean".

## Batch 3 is already staged on this list

walk-forward-backtest (tmo 120 vs 159 min measured), genome-evolution (30 vs 105), peer-claim-verification (10 vs 109.8), paper-pilot-daily (25 vs 40.3), correlation-monitor (10 vs 22.4), traditional-test-portfolios (15 vs 16.2), mercury2-retrain (30 vs 25.8, at limit), plus cftc-cot-refresh / stale-branch-cleanup / refresh-creator-updates inside budget.
Those "measured" numbers come from the corpus sweep's cached durations; they are hypotheses until each run is re-read, which is exactly what the scheduled evidence pull does.
