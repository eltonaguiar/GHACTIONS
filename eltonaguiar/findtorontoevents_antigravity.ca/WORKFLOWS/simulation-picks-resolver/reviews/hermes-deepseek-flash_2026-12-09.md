# Review: simulation-picks-resolver

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 47582996177 (#31, schedule, main, 2026-12-05T23:32Z)
**Verdict: SILENT_FAILURE - the resolver cannot price crypto pairs, so OPEN picks never resolve**

## Evidence
    cur.execute('SELECT id, symbol, entry_price, direction, take_profit, stop_loss FROM simulation_picks WHERE status="OPEN"')
    ...
    $SOLUSDT: No data found, symbol may be delisted
    $BTCUSDT: No data found, symbol may be delisted
    $STRKUSDT: No data found, symbol may be delisted
    $JTOUSDT: No data found, symbol may be delisted
    $PYTHUSDT: No data found, symbol may be delisted

## Why "may be delisted" is the wrong conclusion
BTCUSDT is not delisted. The message is the generic fallback of a price source that cannot resolve the symbol format it
was handed (`BTCUSDT` vs `BTC-USD` / `BTC/USDT`). Every crypto row therefore fails to price, `resolved` stays low, and
the picks stay OPEN indefinitely.

The job is green because a per-symbol miss is treated as a data condition, not an error - correct for one delisted
ticker, wrong when the *entire asset class* misses.

## Recommendation
1. Map symbols per venue before fetching (or use Binance for `*USDT`).
2. Emit `::error` when >90% of a run's symbols return no data, or when `resolved == 0` with OPEN picks present.
3. Note the cadence: the latest schedule run is 2026-12-05, so this resolver has not run in four days either.
