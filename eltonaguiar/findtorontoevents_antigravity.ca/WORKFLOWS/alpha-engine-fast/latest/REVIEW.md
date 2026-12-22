# alpha-engine-fast — RED (re-evidenced 2026-12-22)

**Verdict: RED**

**Run:** 51008595785 (schedule, created 2026-12-22T08:15:54Z, completed 2026-12-22T08:39:24Z, conclusion success, head `0376a72e7403`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T10:36:00Z

## Cited log lines

```
alpha-fast	UNKNOWN STEP	2026-12-22T08:34:43.6473914Z ##[error]27 of 453 strategies failed: contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracement, fear_greed_extreme_dca, gainer_breakout_continuation, gainer_early_momentum_rider, gainer_momentum_portfolio, ichimoku, inverse_forex_zscore_200d_fade (+17 more) -- see per-strategy errors above
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:11.8087501Z   [AUDIT SYNC] pymysql not installed -- skipping MySQL sync
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:11.8088138Z   [AUDIT SYNC] Complete: 0 snapshots, 422 trades, 3 ML metrics, 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:12.1277124Z Nothing to push — local HEAD matches origin/main
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:12.1277772Z Push succeeded on attempt 1
```

## What this establishes

The green wrapper still contains `##[error]27 of 453 strategies failed` (prior 12-13 run: 28 of 453) and the audit-sync step reports `PUSH FAILED` (pymysql not installed) while exiting 0.
RED is held. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-recheck.md`.
