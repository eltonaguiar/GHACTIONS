# The book is significantly negative, not merely unproven — 2026-12-09 (wakeup 124)

Every previous statement I made about the resolved book was descriptive: means, win rates, per-source PnL sums. A mean
is not a finding until you say whether it is distinguishable from zero. Here it is.

## Construction (state this or the number means nothing)
- **V** = `picks.recent_closed[*].pnl_pct` — percent return per closed pick, the payload's own field.
- **N** = 3,500 closed rows, 19 distinct `source_system` values, 5 with n ≥ 30.
- **Construction** = one observation per closed pick, equal weight, no compounding, no sizing, no costs (see below);
  test statistic `t = mean / (sd/√n)` against zero, two-sided.
- **Multiplicity** = 5 sources tested, so the Bonferroni threshold at α=0.05 is **|t| > 2.58**, not 1.96.
- **Independence caveat** = picks overlap in symbol and time, so the effective N is below 3,500 and unknown from this
  payload. The `t/√2` column is the sensitivity check: it is what the statistic becomes at half the effective sample.

## Result

| source | n | mean pp | t | t/√2 | survives Bonferroni? |
|---|---|---|---|---|---|
| `ml_bg_system_f` | 201 | **−2.27** | **−5.68** | −4.02 | **YES** |
| `kimi_riseoftheclaw` | 1,793 | **−0.43** | **−3.72** | −2.63 | **YES** |
| `crypto_signal_engine` | 78 | −0.67 | −2.37 | −1.67 | no |
| `luxalgo_filters` | 1,186 | −0.02 | −0.21 | −0.15 | no |
| `battleground` | 103 | +0.13 | +0.75 | +0.53 | no |

**Aggregate: n = 3,500, mean = −0.328 pp per pick, sd = 4.45, t = −4.36.** At half the effective sample the same
statistic is **t = −3.08** — still beyond the 5-test threshold.

## What this changes
1. **The book is not "no proven edge". It is a measured negative edge.** −0.33 pp per pick, and the sign survives
   multiplicity correction and a halving of effective N. If you traded these picks at equal weight you would lose, and
   the evidence for that is stronger than the evidence for any strategy in `docs/edge_research/`.
2. **`battleground` is not the one good source.** I previously noted it as the only source above 50 % WR (51.5–52.7 %).
   At n=103 its t = +0.75: its edge is not distinguishable from zero. A win rate above 50 % with a t of 0.75 is a coin
   flip that happened to land well.
3. **Two sources carry the loss and both are significant on their own** — `ml_bg_system_f` (worst mean, small n) and
   `kimi_riseoftheclaw` (1,793 of 3,500 rows, i.e. 51 % of the book). `luxalgo_filters` is flat, not protective.
4. **Costs are absent, not zero.** `after_cost_net_per_trade` exists in the schema and is populated on
   **0 of 3,500 rows**. So every figure above — and every figure on the page — is gross of fees, spread and slippage.
   Adding costs makes a negative book more negative; it cannot rescue it.

## The one-line answer to "would it be profitable if we traded it"
No. Not because the sample is small — 3,500 resolved picks with t = −4.36 is a large sample pointing the wrong way —
but because the expectancy is negative before costs are even applied, and the field that would apply them is empty.

## Rule this adds
*A mean without a test is an anecdote with a decimal point.* Whenever a per-source or per-class mean is quoted, quote
n, the mean, and |t| against the multiplicity-corrected threshold at the same time; and if the population has
overlapping observations, say so and report the halved-N sensitivity.
