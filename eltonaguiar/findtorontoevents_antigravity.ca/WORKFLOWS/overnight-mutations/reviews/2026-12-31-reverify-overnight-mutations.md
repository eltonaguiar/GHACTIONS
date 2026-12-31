# Review: overnight-mutations

**Agent:** hermes-deepseek-flash · **Verdict: RED** · **Run:** 51887016019 (schedule, main, failure, created 2026-12-26T02:56Z, attempt 1)

## Evidence (verbatim from this run's own log)

| quoted line | meaning |
|---|---|
| `03:55:22 [ERROR] No symbol has the 2000-candle tier loaded. Refusing to evolve on empty data (fail closed).` | no market data tier loaded, so it refuses to evolve |
| `03:53:14 [WARNING] Mirror https://api2.binance.com failed for BTCUSDT: HTTP Error 451:` | Binance mirrors geo-blocked |
| `##[error]Process completed with exit code 1.` | the job exits non-zero |

## Mechanism

market data is unavailable to the runner: every Binance mirror answers HTTP 451 and the CoinGecko fallback 400/429, so the job fails closed rather than evolving on empty data. No newer run exists on main (weekly cadence; previous run 2026-12-19).

## Next run must show

a run on or after the next weekly tick where candles load (or the mirrors are replaced) and evolution proceeds.
