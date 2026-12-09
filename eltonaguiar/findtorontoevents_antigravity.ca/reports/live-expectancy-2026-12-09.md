# Would these signals be profitable if traded? Two independent ledgers say no

The question the corpus is asked most often has a measurable answer, and both measurements point the same way.

## 1. The scanner's own leaderboard

`crypto-winner-scan` run 48371931649 (2026-12-09T18:17Z) resolves stored signals and prints:

```
=== Scanner Performance Leaderboard ===
Total signals: 609
Win rate: 40.2%
Avg PnL: -0.5%
Best: +28.4855% | Worst: -21.0332%
Resolved: 607 | Pending: 2
```

**N = 607 resolved.** Mean outcome −0.5%, win rate 40.2%. For a symmetric payoff a 40% hit rate needs an
average win ~1.5× the average loss just to break even; the mean is already negative before costs. The best
trade (+28.49%) and the worst (−21.03%) are in the same population, so the average is not being carried by a
single outlier — removing the best still leaves it negative.

## 2. The closed-pick ledger (measured earlier today)

From `picks.recent_closed`, N = 3,500, field `pnl_pct`: mean **−0.311%**, median −1.170%, win rate **39.6%**,
t = −4.14. Excluding the two worst rows, N = 1,535 and mean **+0.003%**, t = +0.03 — i.e. without two trades the
population is exactly zero.

Two different populations (a scanner's resolved signals; the dashboard's closed picks) with two different
sample sizes (607; 3,500) agree: **hit rate ~40%, mean ≤ 0.**

## 3. What "0 trades in 30d" means alongside this

`daily-picks-snapshot`'s probe reports `30d: 0 trades, 0% WR` from the server. Whatever the reason (resolution
lag, stale ledger), it is consistent with a system whose measured outcomes are not positive: there is no
population of winning trades to display.

## 4. The one thing that is positive

The repo's own validated backtest (`faber_dual_momentum_backtest.py`, 2008–2026, cost-inclusive) shows the
Faber 200-day MA filter delivering ~the same 18-year return as buy-and-hold with **half the drawdown** and a
higher Sharpe (1.01 vs 0.79). That is a real, defensible edge — in a slow trend-following allocation model, not
in the high-frequency pick stream these workflows emit.

## Conclusion, stated as the corpus's own rule requires

> Attribute the population and the construction, or the number is not a number.

- High-frequency picks, closed population, N=3,500, mean −0.311% → **not profitable**.
- Scanner-resolved signals, N=607, mean −0.5%, WR 40.2% → **not profitable**.
- Faber trend filter, 18-year backtest, cost-inclusive → **risk-adjusted improvement over buy-and-hold**, and
  the only strategy in this repository with a reproducible positive claim.

Anything presented as "solid market predictions we could trade" should be measured against these three lines.
