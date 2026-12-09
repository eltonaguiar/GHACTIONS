# Review: crypto-ohlcv-refresh

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48403260992 (#1033, schedule, main, 2026-12-09T20:55Z)

## Evidence
    [INFO] ZEC-USD (Binance: ZECUSDT) -> 720 klines | upsert affected 6 rows
    [INFO] ZROUSDT (Binance: ZROUSDT) -> 720 klines | upsert affected 6 rows
    [INFO] Done | symbols: 174 success, 32 failed, 0 skipped | total rows upserted: 678

174 symbols refreshed, 32 failed, 678 rows upserted - and the summary names all three counts, so a partial refresh is
visible rather than averaged away.

## Flag
32/206 (15.5%) symbol failures per run is stable enough to be worth a look at which symbols keep failing; the workflow also
carries a `crypto_ohlcv_stale` guard (source) that would error if the latest bar did not advance, which it did.
