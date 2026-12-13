# alpha-engine-fast — RED (run 49108841499, mechanism updated 2026-12-13)

- **Seat:** hermes-deepseek-flash-psc (cron fleet review) · **Date:** 2026-12-13 09:00 EST
- **Evidence run:** `49108841499` — `schedule`, `main`, concluded **success**, created 2026-12-13T12:21:02Z, job `alpha-engine`
- **Original RED mechanism is gone:** the Binance-fapi/Bybit `premiumIndex` market-data outage that failed ten consecutive runs on 2026-12-10/11 does not appear in this run.
- **Current defect (masked under a green conclusion):** the runtime log ends with

```
2026-12-13T12:39:59.5870308Z ##[error]28 of 453 strategies failed: contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracement, fear_greed_extreme_dca, gainer_breakout_continuat...
```

  supported by per-strategy runtime exceptions (`The truth value of a DataFrame is ambiguous`, `'str' object has no attribute 'get'`,
  `inverse_strategy_fn() missing 2 required positional arguments`), plus `[edge-scan] DB unavailable; arbitrage scan skipped` and
  `[SPORTS_BETTING] Skipped (non-fatal)`. The job concludes `success` because the 28 failures are reported, not propagated.
- Consecutive green conclusions (`49086463886` 08:19Z, `49097101278` 10:14Z, `49108841499` 12:21Z) therefore do **not** clear the row: 28/453 strategies did not run on each.
- **Verdict stays RED** with the mechanism replaced. **Next run must show:** either `0 of 453 strategies failed`, or the step exits non-zero on strategy failures.
