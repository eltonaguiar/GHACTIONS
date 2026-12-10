# Financial answer, current payload: 40.0% WR, −0.535%/trade, and one of six large-sample strategies is positive

**Measured 2026-12-10T15:36:43Z** on `dashboard_data.json` (`generated_at 2026-12-10T13:13:17Z`, 143 min old at read, 20.4 MB decoded).

## The book

| | |
|---|---|
| closed rows in this payload (`picks.recent_closed`) | **3,500**, all with a numeric `pnl_pct` |
| win rate | **40.0%** (1,399 / 3,500) |
| mean gross | **−0.2954%** per trade |
| mean net at a stated 0.24% cost | **−0.5354%** per trade |
| sum gross / sum net | **−1,033.9%** / **−1,873.9%** |
| payload summary | `total_closed_picks 15,781`, `valid_closed_picks 8,903`, **`integrity_excluded 6,292`** |
| active rows on display | **11** |

Two numbers matter more than the rest:

1. **39.9% of closed picks (6,292 of 15,781) are excluded on integrity grounds.** The book that would be traded is the 8,903
   "valid" rows, and the 3,500-row window analysed here is the recent slice of it.
2. **A 40% win rate with a −0.30% average gross move cannot survive any cost.** At 0.24% round-trip the expectancy is −0.54% per
   trade; 3,500 trades at that rate is −1,874 percentage points of cumulative damage.

## Which strategies do it

91 strategies appear in the window. Only **six** have N ≥ 100, and **one of those six is net-positive**:

| strategy | N | WR | gross | net @0.24% | contribution |
|---|---|---|---|---|---|
| **`rs-breakout-scout`** | **145** | **52.4%** | **+0.649%** | **+0.409%** | **+59 pp** |
| `luxalgo_confluence` | **1,158** | 41.0% | +0.046% | −0.194% | **−224 pp** |
| `momentum-factor` | 114 | 46.5% | −0.153% | −0.393% | −45 pp |
| `intermarket-flow-scout` | 109 | 45.0% | −0.010% | −0.250% | −27 pp |
| `adx-trend-scout` | 103 | 46.6% | −0.034% | −0.274% | −28 pp |
| **`extreme_fear`** | **188** | **29.3%** | **−2.053%** | **−2.293%** | **−431 pp** |

- **`extreme_fear` is 23% of the entire loss on its own** (−431 of −1,874 pp) from 5.4% of the volume. A 29.3% win rate with a
  −2.05% average gross move is not a strategy that needs tuning; it needs to stop emitting.
- **`luxalgo_confluence` is a third of all volume** (1,158 of 3,500) at −0.194%/trade. It is near break-even gross — the loss is
  almost entirely the cost assumption, which means it is a **cost sink**, not a signal with a bad edge.
- `crypto_signal_engine` (N=73) wins **12.3%** of the time — below any noise floor worth defending.
- The only small-N positives are thin: `vwap_deviation_reversion_eth_v1` N=92 at +0.034% net, `vol-contraction-scout` N=84 at
  −0.014% (negative once rounded honestly).

## Where the output goes

The payload is the `/audit` data source: it carries `picks.active` (11 rows displayed), `picks.recent_closed` (what the numbers
above are computed from), and a `summary` block with the integrity split. Nothing here feeds an execution path — these are
**monitoring/allocation** picks, and the numbers say that is the correct posture: at −0.54% expectancy, sizing any of this would
convert a measurement problem into a loss.

## The one thing worth escalating

`rs-breakout-scout` is the only large-sample strategy with positive net expectancy (N=145, 52.4% WR, +0.649% gross). Its
**contribution is +59 pp** against a book that loses 1,874 — it is not a rescue, and 145 trades is not a power calculation. But it
is the only row in this table that would survive being handed to a forward test, and it deserves one rather than another
backtest.

## Not yet validated

Run `48568899420` was still in step `13` (started 15:12:44) at this timestamp, so **#2062's batching and #2070's `timestamp_utc`
fix remain unvalidated**. Nothing in this report depends on them — the financial numbers come from the deployed payload, not from
the sync path.
