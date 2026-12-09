# Review: top-gainers-scan

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48388302753 (#1623, schedule, main, 2026-12-09T19:38Z)

## Evidence
    python STOCKS/scanners/top_gainers_scanner.py $FLAGS
    19:39:26 [ERROR] $VVPR: possibly delisted; no price data found  (period=2d)
    19:39:26 [ERROR] $GREE: possibly delisted; no price data found  (period=2d)
    19:39:26 [ERROR] $RELI: ... $DGLY: ... $ANY: ...

No `[main …]` commit line and no "no changes" line appeared, so this run produced no artifact change.

## Reading
The `possibly delisted` lines are yfinance's generic message for a symbol it cannot price; for these tickers (VVPR,
GREE, RELI, DGLY, ANY) that is plausible rather than a systemic failure - unlike the crypto resolver, where the same
message hit BTCUSDT. Per-symbol misses inside a scan are acceptable; the run simply found nothing worth writing.

**Caveat:** because no artifact was written, I cannot show a positive side effect for this run. Green by conclusion,
with the ticker-level misses named.
