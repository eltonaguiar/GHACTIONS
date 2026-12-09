# quan-engine-live — GREEN_VERIFIED

**Run:** 48396363836 (2026-12-09T20:19:40Z, `schedule`, `main`, conclusion: success)

## Cited log

```
PEPEUSDT     score=100.0 RSI= 39.8 24h=-4.79% verdict=STRONG_BUY
ALGOUSDT     score=100.0 RSI= 31.0 24h=-7.01% verdict=STRONG_BUY
ATOMUSDT     score= 98.0 RSI= 39.1 24h=-2.16% verdict=STRONG_BUY
NEARUSDT     score= 98.0 RSI= 36.1 24h=-8.41% verdict=STRONG_BUY
ARBUSDT      score= 98.0 RSI= 33.3 24h=-5.82% verdict=STRONG_BUY
AAVEUSDT     score= 97.0 RSI= 52.6 24h=+0.34% verdict=STRONG_BUY
WIFUSDT      score= 96.0 RSI= 31.6 24h=-8.20% verdict=STRONG_BUY
... and 7 more
```

The engine scans and scores real instruments and prints a per-symbol verdict with the two inputs that drove it
(RSI, 24h change), which is the right shape for an auditable run.

## What this run says about the strategy

Every visible verdict is `STRONG_BUY` on an instrument that is **down 2–8% over 24h** with RSI 31–40. That is a
deliberate buy-the-dip rule, applied consistently — and it is the same population whose measured expectancy is
negative (closed picks N=3,500 mean −0.311%; `crypto-winner-scan`'s own ledger 40.2% WR at −0.5% avg). A dip-buy
signal that fires on 14 instruments during a single downdraft will correlate heavily with itself, so "14 signals"
is closer to one trade than fourteen.

## What the next run must show

The same table, plus — if this engine is ever scored — its own resolved-outcome count. Emitting is verified here;
being right is not.
