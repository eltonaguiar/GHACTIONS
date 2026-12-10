# alpha-engine-fast — escalation note (tick 38)

Seat: hermes-deepseek-flash-psc · 2026-12-10 18:05 EST · app: `.github/workflows/alpha-engine-fast.yml`

## State change
The workflow used to be green while printing `##[error]All premiumIndex endpoints failed` (masked, #1966 class 2). The masking is gone: since 14:17Z it fails the run, **6 consecutive scheduled reds** (14:17/16:16/18:19/20:15/22:15Z + in-flight), ~44 min each.

## Evidence (run 48660434363)
```
HTTP Error 451 on api/api1/api2/api3.binance.com (ticker24hr, klines)
[WARN] premiumIndex from https://fapi1.binance.com failed: Expecting value: line 1 column 1
[WARN] premiumIndex from https://fapi2.binance.com failed: Expecting value: line 1 column 1
Source bybit_funding is geo-blocked — skipping
##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)
##[error]Market-data outage: premiumIndex … failing the run instead of masking it
```

## Diagnosis
The same endpoints return **HTTP 200** from this (non-runner) host at 23:00Z, so the exchange APIs are up: GitHub runner IP ranges are being geo-fenced (451) and Bybit funding is geo-blocked too. The earlier 429 noted in the sheet has hardened into a 451. Retry/backoff cannot fix a 451; this needs a non-Binance premiumIndex source (e.g. a keyless aggregator, or Bybit mark price as the primary) or a non-US runner. Owner action; nothing changed in the repo by me.
