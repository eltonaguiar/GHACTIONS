# 2026-12-10T07:45Z — where the money workflows' output goes, and what it would have earned

Measured against the live payload `findtorontoevents.ca/audit/data/dashboard_data.json`
(`generated_at 2026-12-10T05:01:35Z`, 28.9 MB, 8,406 rows across active / active_raw / recent_closed / smart_picks / ueps_kpi).

## Does the output reach `/audit`? Yes - 86 producers

`picks.recent_closed` holds 3,500 closed rows with `source_system` populated. **86 distinct producers reach the page.**
The largest by row count:

| rows | producer |
|---|---|
| 2,487 | `inverse_mutations` |
| 1,828 | `kimi_riseoftheclaw` |
| 1,086 | `luxalgo_filters` |
| 438 | `signal_validation` |
| 343 | `forward_signals` / `incubator_forward` |
| 211 | `battleground` |
| 209 | `ml_bg_system_f` |
| 125 | `stocks_competition` |
| 113 | `copy_trader_clones` |

So the pipelines are wired: their rows appear on the page. The question is what those rows are worth.

## What it would have earned: the three that carry 88% of the volume all lose after cost

Cost = **0.24% round trip** (10 bps fee + 2 bps slippage each side, the same figure measured on the `realtime-challenge`
book). Break-even WR is `avgLoss / (avgWin + avgLoss)` on the *actual* recorded outcomes, not a nominal TP/SL.

| N decided | WR | avg win | avg loss | gross | net | BE WR | beats BE? | producer |
|---|---|---|---|---|---|---|---|---|
| **1,773** | 41.3% | +4.04% | −3.45% | −0.355% | **−0.595%** | 46.0% | no | `kimi_riseoftheclaw` |
| **1,070** | 42.4% | +3.90% | −2.65% | +0.127% | **−0.113%** | 40.5% | yes | `luxalgo_filters` |
| **209** | 53.6% | +1.16% | −0.91% | +0.198% | **−0.042%** | 44.0% | yes | `battleground` |
| 199 | 29.1% | +6.67% | −5.72% | −2.105% | −2.345% | 46.1% | no | `ml_bg_system_f` |
| 73 | 12.3% | +5.72% | −1.55% | −0.652% | −0.892% | 21.3% | no | `crypto_signal_engine` |
| 62 | 16.1% | +4.88% | −3.40% | −2.064% | −2.304% | 41.0% | no | `super_signals` |
| 22 | 59.1% | +1.68% | −2.52% | −0.036% | −0.276% | 60.0% | no | `alpha_engine` |
| 13 | 46.2% | +8.26% | −4.51% | +1.381% | +1.141% | 35.3% | yes | `mega_mutation` |
| 13 | 84.6% | +2.70% | −1.38% | +2.070% | +1.830% | 33.8% | yes | `copy_trader_clones` |
| 4 | 50.0% | +21.96% | +0.58% | +10.693% | +10.453% | 2.6% | yes | `aggregated_picks` |

**Producers with positive net-of-cost expectancy: 3 - at N = 13, 13 and 4.** The three largest (3,052 of 3,452 decided rows,
**88%**) are all negative once cost is applied. `luxalgo_filters` and `battleground` have genuine gross edge and are killed
by 0.24%: they clear their break-even WR but not the fee.

Caveat stated plainly: these are the recorded `pnl_pct` values, not independently re-priced. If the recorded exits are
optimistic, the real numbers are worse, not better.

## The repo's own cost gate agrees, and has been switched off for 25 days

`tools/per_class_cost_gate.py --build` on the same payload:

```
class         n    mean%   cost%  3x_cost%   mult     net%  verdict
BOND         36   -0.126   0.050     0.150  -2.52   -0.176  BLOCK (below_3x_cost)
COMMODITY     5    2.059   0.150     0.450  13.72    1.909  BLOCK (insufficient_sample)
CRYPTO, EQUITY, ETF, FOREX                                 BLOCK (below_3x_cost)
```

Every class fails a 3x-round-trip-cost test on its own numbers.

That gate is not enforced right now: `config/per_class_cost_gate.json` carries
**`generated_at 2026-11-14T21:31:45Z` (609.9 h old)** against `MAX_INDEX_AGE_HOURS = 25.0`, so `load_index()` returns `{}`,
`passes_per_class_cost_gate` fails open, and `after_cost_net_per_trade` is `None` on **all 3,500** closed rows. Nothing in
`.github/workflows/` ever rebuilt the index (`git grep`: zero hits).

PR #1927 adds a report-only step that says so on every regen instead of never. Refreshing the index is deliberately left as
an operator decision, because it would populate the column **and** block every class at once.

## What this means for the original question

- **Does it feed `/audit`?** Yes - 86 producers, all visible.
- **Would we have made money trading it?** No. Three producers have positive net expectancy at N ≤ 13; the three that carry
  88% of the volume are negative after 0.24% cost, and two of those have real gross edge that cost erases.
- **Worth scraping?** The sources are wired and the row flow works; the edge is not there at retail fees. The useful output
  is the measurement, not the picks.
- **Modified approach?** Anything worth keeping has to clear its own break-even WR *plus* 0.24%. `luxalgo_filters`
  (42.4% vs 40.5% BE) and `battleground` (53.6% vs 44.0% BE) are the only two where a cheaper execution model - maker
  fills, lower-fee venue, fewer round trips - could plausibly flip the sign. That is a cost problem, not a signal problem.
