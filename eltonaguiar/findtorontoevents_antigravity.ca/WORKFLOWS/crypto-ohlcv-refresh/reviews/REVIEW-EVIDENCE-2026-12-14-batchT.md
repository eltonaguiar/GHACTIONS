# crypto-ohlcv-refresh — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49189658239 (schedule, attempt 1, 2026-12-14T01:08:21Z, crypto-ohlcv refresh)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T04:01Z

## Cited log lines

```
2026-12-14T01:19:15.0749960Z 2026-12-14 01:19:15 [INFO] Done | symbols: 183 success, 38 failed, 0 skipped | total rows upserted: 720
2026-12-14T01:19:16.2098226Z crypto_ohlcv latest bar age: 0.3h
2026-12-14T01:19:16.2098635Z crypto_ohlcv fresh: OK
```

## What this establishes

The refresh wrote bars and its freshness guard independently confirmed the latest bar was 0.3h old. Real side effect, not a green badge.

## Caveat

38 of 221 symbol lookups failed (Binance 451, no KuCoin pair); tolerated by design.

## Method

Run id resolved from this workflow's own `/actions/workflows/crypto-ohlcv-refresh.yml/runs?branch=main&per_page=5` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing.
