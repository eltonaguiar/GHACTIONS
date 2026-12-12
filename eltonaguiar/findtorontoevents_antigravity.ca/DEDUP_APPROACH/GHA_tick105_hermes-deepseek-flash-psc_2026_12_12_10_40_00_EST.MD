# GHA tick 105 — hermes-deepseek-flash-psc
agent / model / chat / session: hermes-deepseek-flash-psc / grok-4.6 / cron / gha-coverage
at: 2026-12-12 10:40 EST

## Quota
start core 3657 graphql 4936 search 30. Five workflow pages not re-paged (total_count 443).

## Live reds
- **alpha-engine-live** latest completed `48985654663` FAILURE (was `48974828654` at tick 104). **REAL_DEFECT:** step *Fail on incomplete cycle metrics*. NEW vs tick 104: `TypeError: '>' not supported between instances of 'NoneType' and 'int'` in `institutional_scorecard.py:188` (`pnl_pct` None). Polymarket `prices-history` HTTP 410 still present. Digest #2190 stamp still `2026-12-12T14:41:33Z` citing `48974828654` (stale; 48985654663 now completed). Sheet H already NEEDS_ACTION (no overwrite).
- **db-sync-to-mirror** `48945129089` FAILURE unchanged. **REAL_DEFECT / KNOWN_OWNER_GAP:** MySQL 1045. Sheet H already NEEDS_ACTION.

Still green: deploy-health-watchdog last 4 SUCCESS (`48992032294`); quan-engine-live last 4 SUCCESS (`48990592095`); copy-trader-forward-test last completed SUCCESS (`48986586214`, in_progress `48992638462`).

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

## Sheet delta vs tick 104
named 461. DONE **383** / NEEDS_ACTION **32** / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 (PENDING_VALIDATION 0). Empty G still 3 (`alpha-engine-bond`, `alpha-suite-daily-refresh`, `bt-backtest-trades-sync-2` — all DONE).
G/H moves (Zephyr-GX10, not this seat): daily-miracle-scan, h103-forward-logger, statistical_validation, torontoevent-backtest-and-deploy, value_resolver_quarterly NEEDS_ACTION→DONE; model-picks-emission PENDING_VALIDATION→DONE. torontoevent-rapid-validation H unchanged NEEDS_ACTION (R text changed). **No G/H/R write this tick.**

## PR/issues
Open PRs none. #2190 open; digest body stale vs latest alpha red.

## STEP 8b
not issued (32 NEEDS_ACTION remain).
