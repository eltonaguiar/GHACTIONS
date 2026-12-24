# PREREG round 56 - out-of-universe transfer of config (20,), the only fragility-gate survivor

Written 2026-12-24 05:52 EST, BEFORE any number for the new universe was computed.
Motivation is round 55's own stated next step and its own honest caveat: config (20,) of the
15-config sign-vote momentum family passed the iter91 fragility gate on every leg (drop-top-5
+12.37%, 8/8 LOO positive) but was measured ONLY on the 8-symbol core universe it was selected
on. iter64 and iter94 both showed that positive OOS Sharpe on the core flips negative on unseen
symbols. The open question is therefore transfer, not more core-8 tuning.

## Item
Single frozen config, single new universe. NO parameter sweep, NO variant search, NO direction
flip. Trial ledger +0 (this is a robustness check of an existing rule, not a new rule).

## Universe (fixed now; already on disk as daily_ohlcv_holdout_iter94.json)
NEARUSDT, AAVEUSDT, RUNEUSDT, LDOUSDT, ALGOUSDT, HBARUSDT, ICPUSDT, POLUSDT
Common date axis across all 8 (POL listed 2024-09-13, so the axis is truncated, not substituted).
These 8 symbols were used by iter94 but NOT by the sign-vote momentum family, so the config has
never seen them. Survivorship: today-listed only, no delisted control - acknowledged, unresolved.

## Rule (verbatim from round55_complete_criteria.py, unchanged)
pos[t] = sign(close[t-20] - close[t-40]) accumulated as a single-leg vote of L=20 over the
20-day lookback, i.e. pos = sign(closes[:, 20:] - closes[:, :-20]); net = pos[:, :-1] * logret
- 0.0006 * |diff(pos)| (6 bp per unit turnover, identical to round 55). Dollar-neutral by
construction (equal gross long / short, EW within each side).

## Split
Chronological 70/30 on the common axis. Primary split = 70/30 (fresh panel, lane convention since
iter93). Secondary fixed SPLIT=700 (round 54/55 convention) reported as DESCRIPTIVE only, because
on an 832-bar axis it leaves fewer OOS days. Promotion-relevant numbers come from the 70/30 split.

## Pass rule (declared now; TRANSFER requires ALL of 1-5)
1. OOS annualised Sharpe > equal-weight buy-and-hold base OOS annualised Sharpe.
2. BOTH contiguous disjoint OOS halves beat base in annualised Sharpe.
3. 5000-draw paired bootstrap (seed 56) 95% CI of the mean daily difference excludes zero.
4. n_OOS >= 100.
5. Fragility gate: OOS total return after dropping the top 5 days > 0 AND all 8 leave-one-symbol-out
   OOS totals > 0.
Verdict vocabulary: TRANSFER if all pass; NOT_PROVEN otherwise. A pass on this universe is still
NOT_PROVEN for promotion - one universe, no capital, no trade recommendation - it would only mean
the fragility-gate survivor is not obviously universe-specific, which would justify a second
disjoint-universe confirmation next run.

## Kill condition
If OOS Sharpe <= 0 on the new universe, this config joins funding_tilt as a closed negative and no
further runs of the sign-vote family are proposed.
