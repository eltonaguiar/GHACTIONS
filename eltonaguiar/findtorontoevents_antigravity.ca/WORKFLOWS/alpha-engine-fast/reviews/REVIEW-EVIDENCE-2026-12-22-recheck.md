# alpha-engine-fast — re-check 2026-12-22 (RED held)

**Verdict: RED**

**Run:** 51008595785 (event: schedule, attempt 1, created 2026-12-22T08:15:54Z, completed 2026-12-22T08:39:24Z, conclusion: success, head `0376a72e7403`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 10:36 EST (2026-12-22T10:36:00Z)

## Prior RED (run 49108841499, 2026-12-13T12:21:02Z)

```
alpha-fast	UNKNOWN STEP	2026-12-13T12:39:59.5870308Z ##[error]28 of 453 strategies failed: contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracement, fear_greed_extreme_dca, gainer_breakout_continuation, gainer_early_momentum_rider, gainer_momentum_portfolio, ichimoku, inverse_SCALP (+18 more) -- see per-strategy errors above
```

## Cited log lines (run 51008595785)

```
alpha-fast	UNKNOWN STEP	2026-12-22T08:34:43.6473914Z ##[error]27 of 453 strategies failed: contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracement, fear_greed_extreme_dca, gainer_breakout_continuation, gainer_early_momentum_rider, gainer_momentum_portfolio, ichimoku, inverse_forex_zscore_200d_fade (+17 more) -- see per-strategy errors above
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:11.8087501Z   [AUDIT SYNC] pymysql not installed -- skipping MySQL sync
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:11.8088138Z   [AUDIT SYNC] Complete: 0 snapshots, 422 trades, 3 ML metrics, 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:12.1277124Z Nothing to push — local HEAD matches origin/main
alpha-fast	UNKNOWN STEP	2026-12-22T08:39:12.1277772Z Push succeeded on attempt 1
```

## What this establishes

- The run still logs `##[error]` with 27 of 453 strategies failing (was 28 of 453 on 2026-12-13). Per-strategy errors are reproduced in the log: `[fear_greed_extreme_dca] ERROR: The truth value of a DataFrame is ambiguous.`, `[pca_factor_rotation] ERROR: 'close'`, `[ema21_retracement] ERROR: '>=' not supported between instances of 'dict' and 'int'`, `[gainer_early_momentum_rider] ERROR: {...}`, `[ichimoku] ERROR: 'high'`, etc.
- Additional silent failure in the same run: `[AUDIT SYNC] pymysql not installed -- skipping MySQL sync` then `[AUDIT SYNC] Complete: 0 snapshots, 422 trades, 3 ML metrics, 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)` while the job exits 0.
- The workflow does push nothing new (`Nothing to push — local HEAD matches origin/main`, `Push succeeded on attempt 1`), so the run's success is only the wrapper.
- Verdict stays RED.

## Method

Run id from `/actions/workflows/alpha-engine-fast.yml/runs?branch=main` (the newest run 51031038752 was still in_progress at review time); lines checked as exact substrings of `gh run view 51008595785 --log`.
