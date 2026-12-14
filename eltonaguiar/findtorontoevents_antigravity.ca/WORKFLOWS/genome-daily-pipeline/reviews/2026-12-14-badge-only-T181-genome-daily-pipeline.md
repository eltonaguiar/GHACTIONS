# badge-only T181 — genome-daily-pipeline

- workflow file: `.github/workflows/genome-daily-pipeline.yml` (id 281999745)
- run: 49285396699 (schedule), created 2026-12-14T12:23:35Z
- verdict: **NEEDS_ACTION**

```
2026-12-14T12:36:26.5927184Z [OK] Completed 150 backtests
```

Green log prints 'Backtesting 300146 strategies on BTCUSDT/ETHUSDT/SOLUSDT' then 'Completed 150 backtests' — dna_backtester.py:982 slices strategies_to_test[:50] per symbol (deterministic prefix, not shuffled), 150 of 300,146 = 0.05%. Registry top 10 all Sharpe 0.000 / WR 0.00%; quality_engine 'Tradeable signals (score >= 70.0): 0'; picks come from a separate 25-combo list (10 picks). Issue #2297 filed. 0 annotations, 0/10 fails.
