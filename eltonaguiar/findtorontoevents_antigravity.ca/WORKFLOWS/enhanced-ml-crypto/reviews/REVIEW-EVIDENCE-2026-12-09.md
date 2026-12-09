# enhanced-ml-crypto - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x7, http_401_403 x15, rate_limited x4

## Run under review

- run id: `48156314475`  conclusion: `success`  duration: `1035.0s`  branch: `3148108b5e91`
- workflow file: `.github/workflows/enhanced-ml-crypto.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 7 |
| http_401_403 | 15 |
| rate_limited | 4 |
| error_line | 28 |

### module_not_found
    2026-12-07T16:40:50.5333004Z [36;1m# "[external] SPX/VIX fetch failed: No module named 'yfinance'" and then[0m
    2026-12-07T18:42:37.2808097Z [36;1m# "[external] SPX/VIX fetch failed: No module named 'yfinance'" and then[0m

### http_401_403
    2026-12-07T18:56:51.3953063Z [external] OI fetch failed for AVAXUSDT (all sources): 403 Client Error: Forbidden for url: https://api.bybit.com/v5/market/tickers?category=linear&symbol=AVAXUSDT
    2026-12-07T18:57:08.2879273Z [external] OI fetch failed for LINKUSDT (all sources): 403 Client Error: Forbidden for url: https://api.bybit.com/v5/market/tickers?category=linear&symbol=LINKUSDT

### rate_limited
    2026-12-08T12:49:42.5911808Z     [OK] C_random_forest: AUC=0.504 P=0.429 R=0.006 WR=42.9% Sharpe=3.06
    2026-12-08T18:49:00.2689232Z     [OK] B_lightgbm: AUC=0.544 P=0.429 R=0.628 WR=42.9% Sharpe=3.07

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 15 (7196 lines) from `runs/enhanced-ml-crypto/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
