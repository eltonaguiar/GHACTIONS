# PREREG — Round 55: complete promotion-criteria assessment for round 54's best-DSR config

Written 2026-12-24 02:50 EST, BEFORE any computation for this round.

## Item taken from the honest backlog
Round 54 ended with: "Next: Full 5000-draw bootstrap CI computation and disjoint OOS
half assessment required for final verdict." That is the cheapest unrun item. No new
configs, no parameter tuning, no new data.

## Hypothesis
Config (20,) — the highest-DSR member of round 54's 15-config sign-vote momentum family
(singles {10,20,30,40,50} + pairs from the same set) — has OOS performance distinguishable
from an equal-weight buy-and-hold base portfolio of the same 8 symbols.

## Data (frozen for this test)
`C:/Users/zerou/repos/strategy_lane/daily_ohlcv_<SYM>.json`, 8 symbols
(BTCUSDT ETHUSDT BNBUSDT ADAUSDT DOTUSDT DOGEUSDT SOLUSDT XRPUSDT), 999 daily bars each,
2024-03-30 .. 2026-12-23 UTC (Binance kline list schema [ts,o,h,l,c,v]).

## Harness (identical to round 54 dsr_compute.py, loader adapted to kline schema only)
- pos_t = sign( sum_{L in cfg} sign(C_t - C_{t-L}) ), entries flat before lookback.
- net_t = pos_{t-1} * logret_t - 0.0006 * |pos_t - pos_{t-1}|   (6 bps/side)
- Portfolio return per day = equal-weight mean across the 8 symbols.
- IS = first 70% of usable bars; OOS = trailing 30% (chronological, untouched by selection
  other than the config choice already made in round 54).
- Base = equal-weight buy-and-hold of the same 8 symbols, same OOS window, no cost
  (same base convention as rounds 46/50-53).

## Pass rule (all five required, standing rules)
1. OOS annual SR (config) > OOS annual SR (base), same window.
2. Each of the two contiguous disjoint OOS halves: config annual SR > base annual SR
   measured on that same half.
3. 5000-draw paired bootstrap (resample OOS days with replacement, seed=55) 95% CI of the
   mean daily difference (config - base) excludes zero.
4. n_OOS >= 100.
5. DSR of config (20,) across the 15-config accumulated family >= 0.95.
   (Round 54 computed 0.939439 -> expected FAIL; recorded to close the item honestly.)

## Secondary fragility gate (iter91 standard, adopted as lane standard 2026-12-24)
Config OOS total P&L must remain > 0 after (a) removing the 5 best OOS days and
(b) each leave-one-symbol-out run. Failure => tag FRAGILE.

## Verdict labels
PROVEN only if criteria 1-5 all hold AND the fragility gate passes. Otherwise NOT_PROVEN,
with FRAGILE appended if the fragility gate fails. No promotion, no unfreeze, no trade
recommendation. Paper only, zero capital.

## Trial ledger
+0 configs. This is an evaluation of an already-counted trial, not a new trial.
