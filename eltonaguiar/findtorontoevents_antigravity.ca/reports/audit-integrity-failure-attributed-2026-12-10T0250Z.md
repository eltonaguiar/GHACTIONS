# The /audit integrity banner: what it measures, what it misses, and the two strategies responsible

The dashboard shows `DATA INTEGRITY FAILURE - DO NOT TRADE ON THESE NUMBERS`. This traces that banner to named rows.

## The banner is correct - and `ok: true` does not mean "passed"

`db_health.json` (generated 2026-12-10T01:05:51Z, 5 checks, 587 s) reports `checks_passed: 3, checks_failed: 2,
any_red: true, banner_should_show: true`. Every individual check carries `ok: true`, including the two that failed:

| check | `ok` | `data.tier` | `data.threshold_pass` |
|---|---|---|---|
| `open_bloat` | true | **red** | **false** |
| `ghost_rows` | true | **red** | **false** |
| `status_standardization` | true | green | true |
| `won_pnl_contradiction` | true | green | true |
| `pnl_integrity` | true | green | true |

So `ok` means *the check ran*, and the verdict is `data.tier`. That is a naming trap worth stating plainly: anyone
filtering on `ok` would conclude five clean checks and no banner.

## The two failures, attributed

**`ghost_rows`: 24,066 rows = 14.8% of `trading_picks` (162,725).** All 24,066 sit in **11 cohorts**, and the
class/strategy split is not broad - it is two producers:

| cohorts | class / strategy |
|---|---|
| **10** | `MEMECOIN` / `meta_strategy` |
| **1** | `EQUITY` / `vt_equity_two_day_rsi_reversal` |

Largest, and what "ghost" means concretely:

```
DOGEUSDT LONG  pnl_pct = 1.3226   n = 3,569   distinct_entries = 1
```

3,569 closed rows for one symbol/direction, at **one** PnL value, from one entry. The same shape repeats across
PEPEUSDT (2,052 at 5.0847), FLOKIUSDT (2,043 at -2.9926), BONKUSDT (2,043), SHIBUSDT (1,836), WIFUSDT (2,017 and 2,763),
ORDIUSDT (1,692), DOGEUSDT again (1,772), and AAPL/vt_equity_two_day_rsi_reversal (1,119 at 1.3572). These are duplicate
resolutions, not 24,066 distinct trades.

**`open_bloat`: 61,935 rows are open in `trading_picks` while only 32 are active** - 61,903 open-but-not-active (38.0% of
the table). `bt_backtest_trades` is worse in absolute terms: 31,242,786 open of 34,653,623.

## The part that matters for reading the dashboard

**The 24,066 ghost rows are not in the slice the headline is computed from.** The `/audit` payload's `recent_closed` is
3,500 rows:

```
CRYPTO 1902 · EQUITY 800 · ETF 593 · FOREX 164 · BOND 36 · COMMODITY 5
MEMECOIN rows: 0        meta_strategy rows: 0
largest constant-PnL value in the slice: no value appears more than ~20 times
```

So the banner and the headline measure **different populations**: the banner is a DB-wide check over `trading_picks`
(162,725 rows, 14.8% ghost), the headline is computed from a 3,500-row slice that contains none of the contaminated
cohorts. Both conclusions are "not tradeable", but for different reasons, and the page does not say which is which.

## What this does not change

The clean slice still loses money: compounding its 3,500 rows in order gives **-100.00%** (with or without the page's
±2% per-trade cap), and the rendered headline is **-98.01%** with `full ledger: -99.00%`. Removing the ghost rows would
make the DB statistics honest; it would not make the book profitable.

## Actionable, in order of scope

1. **`meta_strategy` (memecoins) and `vt_equity_two_day_rsi_reversal` (AAPL) resolve the same pick thousands of times.**
   A closed row should be unique per (strategy, symbol, direction, entry_time). Until that holds, the DB-wide WR/PF
   figures over `trading_picks` cannot be quoted - which is exactly what the banner says.
2. **61,903 open-but-not-active rows** want a terminal-state sweep or an `active` definition that matches reality.
3. The page should state which population each number comes from; otherwise a reader cannot tell whether the banner is
   about the headline or about a table they are not looking at.
