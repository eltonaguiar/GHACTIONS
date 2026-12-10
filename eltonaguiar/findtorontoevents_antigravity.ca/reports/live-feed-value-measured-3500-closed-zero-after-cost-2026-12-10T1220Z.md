# The live feed, measured: 3,500 closed rows, 0 with an after-cost number

**When:** 2026-12-10 ~12:20Z · **Source:** live `audit/data/dashboard_data.json` (`generated_at 2026-12-10T09:24:56Z`) · **API calls: 0**

## Why after-cost coverage is the first number

`after_cost_net_per_trade` is the field `/audit` uses to state what a pick earned net of trading cost. On the live payload:

| | |
|---|---|
| closed rows | **3,500** |
| rows with a numeric `after_cost_net_per_trade` | **0 (0.0 %)** |

Every row carries `pnl_pct`; not one carries the after-cost figure. That is the same defect logged earlier from the other side —
`config/per_class_cost_gate.json` is >600 h old against a 25 h `MAX_INDEX_AGE_HOURS`, so the loader fails open and the field is
never populated. Quantified now as a coverage number rather than a stale-file flag: **the page cannot tell you whether anything
survived costs, for any of its 3,500 rows.**

## By producer (closed book, gross)

| source | N | WR % | mean `pnl_pct` | net after a 0.24 % round trip |
|---|---|---|---|---|
| `kimi_riseoftheclaw` | 1,755 | 41.6 | −0.307 | −0.547 |
| `luxalgo_filters` | 953 | 39.7 | −0.032 | −0.272 |
| `battleground` | 209 | **53.6** | **+0.202** | **−0.038** |
| `ml_bg_system_f` | 198 | 29.3 | −2.083 | −2.323 |
| `alpha_engine` | 159 | 29.6 | −0.543 | −0.783 |
| `crypto_signal_engine` | 67 | 11.9 | −0.675 | −0.915 |
| `super_signals` | 62 | 16.1 | −1.310 | −1.550 |

The top three producers are **83 % of the closed book** (2,917 of 3,500).

**One source clears break-even gross: `battleground`, at +0.202 % with N=209 and a 53.6 % win rate.** At the 0.24 % round-trip cost
this corpus has used throughout, it lands at **−0.038 %** — still negative, and within noise at that sample. So the honest
sentence is: **0 of 7 producers with N ≥ 20 is net-positive after a 0.24 % cost.**

Two small samples are positive and worth watching, not trading: `copy_trader_clones` (N=13, +2.070 %) and `mega_mutation`
(N=13, +1.381 %). At N=13 the confidence interval on a mean spans most of the plausible range.

## What is actually live

`picks.active` holds **17 picks**, and the largest single block is **7 from `etf_sector_rotation`** — the trend-aware allocation
emitter built on the pre-registered Faber 200-day-MA backtest (7.39× over 18 years, Sharpe 1.01, −18.8 % max drawdown versus
buy-and-hold's 7.93×/0.79/−46.3 %). The rest: `incubator_battleground` 3, `regime_terminal` 2, `commodity_carry_momo` 2,
`pm_macro_expansion` 1, `non_crypto_consensus` 1, `forward_signals` 1.

So the feed's *live* content is dominated by the one strategy in the repo that has a cost-inclusive, pre-registered backtest — while
the *closed* book that drives the headline WR/PF is dominated by three high-frequency crypto producers that are all negative.

## Direct answers to the standing questions

- **Do financial workflows provide value?** They run, they write data, and the data reaches `/audit`. As *profit* evidence: no.
  The dominant producers are negative gross; the only one that is positive gross is negative net.
- **Where does the output go?** Into `dashboard_data.json` → the page. But the after-cost column is empty for 100 % of rows, so
  the page cannot show the one number that matters for a decision.
- **Would trading it be profitable?** On this evidence, no. The one live block with a defensible edge (`etf_sector_rotation`) is
  an allocation strategy with an 18-year backtest, not a claim about the 3,500-row closed book.
- **Leave, scrape, or modify?** Leave the producers running — they are the measurement apparatus, and the corpus needs their
  output to keep scoring them. The fix is not to stop them; it is to refresh `per_class_cost_gate.json` so
  `after_cost_net_per_trade` stops being null, which turns an unanswerable question into a table.
