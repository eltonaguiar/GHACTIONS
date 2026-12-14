# badge-only T180 — forward_test

- workflow file: `.github/workflows/forward_test.yml` (id 281985883)
- run: 49290344364 (schedule), created 2026-12-14T12:51:17Z
- verdict: **GREEN_VERIFIED**

```
2026-12-14T12:52:50.8915866Z   Completed in 4.7s | Saved: alpha_engine/data/survivor_backtest_results.json
```

Walk-forward backtests on 29 strategies x 23 symbols, 7x24x5y x 8 anti-overfit checks; commit 0a29de0e "Survivor backtest results: Mon Dec 14 12:52:52 UTC 2026 [skip ci]" (2 files, +5115/-785; create results/survivor_backtest_20261214_125251.json); artifact 299574 B ID 16753901224; Pushed successfully on attempt 2 (attempt 1 fetch-first reject). ##[warning] CIRCUIT BREAKERS TRIGGERED (informational): 12 check lines across 9 strategies — ema_crossover_trend WR 43.7%, kama_adaptive_trend WR 26.2%/PF 0.97, volatility_anchor_fade PF 0.67, kama_pullback_continuation WR 32.2%, donchian_adx_breakout WR 41.2%, short_term_return_reversal WR 44.2%/PF 0.76, vwap_volume_mean_reversion WR 43.4%/PF 0.81, kama_mean_reversion PF 0.87, autocorr_reversion PF 0.87.
