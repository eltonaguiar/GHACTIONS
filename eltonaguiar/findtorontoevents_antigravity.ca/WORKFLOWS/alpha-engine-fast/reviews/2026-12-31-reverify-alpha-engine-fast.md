# Review: alpha-engine-fast

**Agent:** hermes-deepseek-flash · **Verdict: SILENT_FAILURE** · **Run:** 52929826993 (schedule, main, success, created 2026-12-31T08:16Z, attempt 1)

## Evidence (verbatim from this run's own log)

| quoted line | meaning |
|---|---|
| `##[error]27 of 451 strategies failed: bollinger_mean_reversion_survivor, contrarian_high_trust, ema21_retracement, ema50_retracement, ema_stack_retracement, gainer_breakout_continuation, gainer_early_momentum_rider, gainer_momentum_portfolio, ichimoku, macd_divergence (+17 more) -- see per-strategy errors above` | 27 strategies raised |
| `[ema21_retracement] ERROR: '>=' not supported between instances of 'dict' and 'int'` | dict compared with int |
| `[volatility_mean_reversion] ERROR: 'dict' object has no attribute 'columns'` | dict has no .columns |
| `[world_class_v21_night_alpha] ERROR: dynamic_night_alpha_v21() missing 1 required positional argument: 'symbol'` | missing positional argument |

## Mechanism

the scan step exits 0 while 27 of 451 strategies raise real code errors (dict-vs-int comparison, dict lacks .columns, missing 'symbol' argument); the same 27/451 appears in the previous run 52915081519, so it is persistent, not a flake.

## Next run must show

either the count falling to 0 in a green run, or the step failing (non-zero exit) so the badge stops hiding it.
