# PREREG — Round 58 — turnover/cost sensitivity of frozen config (20,) across all three universes

Written BEFORE any 10bp/15bp/20bp number was computed. 2026-12-24 11:57 EST.

## What is under test
Sign-vote momentum, config L=20 ONLY, rule byte-identical to rounds 55/56/57
(`pos = sign(close[t-20] - close[t-40])`, dollar-neutral EW, one unit per symbol per side).
The only thing that changes is the per-unit-turnover cost assumption, which was fixed at 6 bp in
rounds 55-57 and was never measured at any other level (flagged in round 56, still unrun).

Three universes, all already on disk, all evaluated with the same harness:
- U1 core-8: `daily_ohlcv_<SYM>.json`, BTC/ETH/BNB/ADA/DOT/DOGE/SOL/XRP
- U2 NEAR-group: `daily_ohlcv_holdout_iter94.json` (NEAR/AAVE/RUNE/LDO/ALGO/HBAR/ICP/POL), 832 bars
- U3 APT-group: `daily_ohlcv_holdout_iter93.json` (APT/ARB/OP/SUI/INJ/SEI/TIA/PEPE), 999 bars

Cost levels pre-declared once, all reported: 0, 6 (baseline), 10, 15, 20 bp.
Primary split 70/30 per universe (n_OOS>=100 requirement), plus the fixed-700 descriptive variant
where the axis permits.

## Pre-registered pass rule (COST_ROBUST)
ROBUST iff, at **10 bp** and on **all three universes**:
- C1: OOS annualised Sharpe (10bp) > OOS Sharpe of the EW buy-and-hold base (base is cost-free, unchanged);
- C2: OOS mean daily net return (10bp) > 0 — i.e. the sign of the edge does not flip when cost rises 67%;
- C3: Sharpe(10bp) >= 0.5 x Sharpe(6bp) on the same OOS window (no cliff).
Otherwise write COST_FRAGILE. 15 bp and 20 bp are reported descriptively only and cannot change the verdict.

## Why 10 bp
6 bp was the assumed per-unit-turnover cost inherited from the family's construction. A doubling-plus
(10bp) is the standard stress the lane applied to donchian (iter100 G3) and is the largest round-number
increment that is still plausible for a liquid major-perp taker fee plus half-spread. 20 bp is the
"retail/unfavourable venue" bound and is descriptive.

## Explicit non-actions
- No config sweep, no L re-selection, no direction flip, no pooling of universes into one number.
- Trial ledger: **+0** — cost is an assumption parameter, not a fitted degree of freedom; no new
  strategy family member enters the DSR family, and the DSR/PBO rejection (iter22) is untouched.
- Promotion still requires all five standing criteria; this round can only *demote*, never promote.

Paper only, zero capital, no trade recommendation.
