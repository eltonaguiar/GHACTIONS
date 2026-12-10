# Why the ML health report froze in May: one unbound variable, every short pick

**Measured 2026-12-10T17:47:11Z** from the log of run `48593673333` (the validated run) and `alpha_engine/feature_health.py` on `main`.

## The log line that explains everything

```
[FEATURE HEALTH] Report failed (non-fatal): cannot access local variable 'btc_trend'
where it is not associated with a value
```

## The code

`feature_health._extract_ml_features()` reconstructs features for picks that predate `ml_features_at_entry`. It assigned
`btc_trend` **inside the `BUY`/`LONG` branch only**, then used it in the `SELL`/`SHORT` branch:

```python
if direction in ("BUY", "LONG"):
    btc_trend = float(ml_feat.get("btc_24h_change_norm", 0) or 0) if ml_feat else 0.0
    feat["direction_market_alignment"] = 1.0 * btc_trend
elif direction in ("SELL", "SHORT"):
    feat["direction_market_alignment"] = -1.0 * btc_trend   # UnboundLocalError
```

**Any short pick raised.** `forward_validator.py:3668` calls `generate_health_report()` once per generation cycle inside a
`try` that prints `Report failed (non-fatal)` and continues — so the report was never rewritten, and nothing failed.

## The freeze, measured

| | |
|---|---|
| `feature_health_report.json` `generated_at` | **2026-05-27T06:11:32Z** — 197 days |
| its sample | `total_picks_analyzed: 5`, `alive_features: 2 / 32` |
| `ml_health_status.json` from that run (17:07:35Z) | `action: halt`, `ml_trading_enabled: false`, `ml_position_multiplier: 0.0` |

**No GitHub Actions workflow regenerates it either** — grepping all 462 stored workflows for `feature_health`,
`generate_health_report`, `hourly_performance_monitor`, `improvement_cycle`, `backfill_ml_features` and `ml_health_monitor`
returns **zero hits**. The only in-process caller is `forward_validator`, and it has been raising on the first short pick
ever since.

## Shipped: PR #2092

Hoist `btc_trend` above the branch with an `isinstance(ml_feat, dict)` guard. LONG behaviour unchanged, SHORT stops raising.
`tests/test_feature_health_btc_trend.py`, 6 stdlib cases: **`Ran 6 tests ... OK`** on the branch, and against unpatched
`main` **three ERROR with the exact production message**.

It pairs with **PR #2091** (the monitor read `features_online`/`active_features` while the report writes `alive_features`, so
`features_online` was always 0; and a report older than 7 days now fails closed *with its age in the reason*).

## What the next run must show

1. `[FEATURE HEALTH] Score=… (n/32 alive)` instead of `Report failed (non-fatal)`
2. a new `generated_at` in `feature_health_report.json`, with a sample larger than 5 picks

Only then can the halt be re-evaluated on real data. **The ranker still does not score** (champion expects 8 features, runtime
builds 37, `FEATURES` declares 39) — a separate retrain-or-subset decision, not shipped.

## Rule

**A `try/except` that prints "non-fatal" turns a hard crash into a silent freeze.** This one cost 197 days of ML gating —
and it took reading the log of a *passing* run to see it.
