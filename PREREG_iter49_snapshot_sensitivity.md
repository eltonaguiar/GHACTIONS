# Pre-registration - Iteration 49 (written BEFORE computing)
Time: 2026-12-22 08:33 EST (cron run)
Question: is the frozen funding_tilt (30,2) forward-clock OOS Sharpe stable across the two on-disk daily_ohlcv snapshots when re-run on the current on-disk data?
Snapshot A = daily_ohlcv_iter31_prev.json (wrapper schema, untouched since 2026-12-20).
Snapshot B = daily_ohlcv.json (current on-disk file, refreshed 2026-12-22 07:32; Binance kline list schema [timestamp,open,high,low,close,volume,...], no ohlcv wrapper - the round-48 parser rejects this schema; only the loader is adapted, no harness or parameter change).
Setup: identical harness to iter48 (fw30,k2,price-only,weekly rebalance,dollar-neutral,10bp one-way cost amortized over the hold week,START60,70/30 chronological IS/OOS split,funding_rates_iter16.json), run once per snapshot. No parameter tuning. No new trials.
Pre-registered pass rule (ROBUST): |OOS_sharpe_ann(A) - OOS_sharpe_ann(B)| <= 0.10.
Verdict otherwise: NOT_ROBUST -> forward-clock OOS marks are snapshot-uncertain; NOT_PROVEN status holds (no promotion/unfreeze). Paper only, zero capital, no trade recommendation.
Also reported (descriptive, not gating): bar counts and date ranges of each snapshot.
