# PREREG round 57 - second disjoint unseen universe for config (20,)

Written 2026-12-24 08:57 EST, BEFORE any result for this universe was computed.

Item: round 56's own stated next step, verbatim - "a *second* disjoint unseen universe with the
same frozen config (planned pool: APT/ARB/OP/SUI/INJ/SEI/TIA/PEPE, already on disk as
daily_ohlcv_holdout_iter93.json), requiring the identical five criteria; two independent transfers
plus the core would be the first evidence in this lane that survives a universe shuffle."

No new rule, no parameter sweep, no variant search, no direction flip. One frozen config, one
pre-registered evaluation. Trial ledger +0.

## Universe (fixed now; already on disk)
APTUSDT, ARBUSDT, OPUSDT, SUIUSDT, INJUSDT, SEIUSDT, TIAUSDT, PEPEUSDT.
Inspection before pre-registration (shapes only, no returns computed): 999 bars each,
common axis 999 bars, 2024-03-30 .. 2026-12-23 UTC, no truncation needed.
These 8 symbols appear in no prior sign-vote momentum run (family seen only the core 8 and, in
round 56, the NEAR/AAVE/RUNE/LDO/ALGO/HBAR/ICP/POL panel), so they are disjoint from both.
Survivorship: today-listed only, no delisted control - acknowledged, unresolved, unchanged.

## Rule (verbatim from round56_universe_transfer.py / round55_complete_criteria.py, unchanged)
pos[t] = sign(close[t-20] - close[t-40]); net = pos[:, :-1] * logret - 0.0006 * |diff(pos)|
(6 bp per unit turnover), dollar-neutral EW long/short by construction. L=20 only.

## Split
Chronological 70/30 on the 999-bar common axis: split = int(T_ret * 0.7), primary and
promotion-relevant. Secondary fixed SPLIT=700 reported as DESCRIPTIVE only.

## Pass rule (declared now; TRANSFER requires ALL of 1-5)
1. OOS annualised Sharpe > equal-weight buy-and-hold base OOS annualised Sharpe.
2. BOTH contiguous disjoint OOS halves beat base in annualised Sharpe.
3. 5000-draw paired bootstrap (RNG seed 57) 95% CI of the mean daily difference excludes zero.
4. n_OOS >= 100.
5. Fragility gate: OOS total after dropping top 5 days > 0 AND all 8 leave-one-symbol-out OOS
   totals > 0.
Verdict vocabulary: TRANSFER if all pass; NOT_PROVEN otherwise. Even a full TRANSFER is NOT a
promotion: paper only, zero capital, no trade recommendation, and the survivorship caveat stands.
A clean TRANSFER across core + two disjoint unseen universes is the first cross-universe
consistency evidence in this lane and would justify proposing a forward-only (2026-12-24 onward)
shadow clock as the next item.

## Kill condition
If OOS annualised Sharpe <= 0 here, config (20,) joins funding_tilt as a closed negative: no
further out-of-universe runs of the sign-vote family, and the lane records the round-56 positive
as universe-specific.
