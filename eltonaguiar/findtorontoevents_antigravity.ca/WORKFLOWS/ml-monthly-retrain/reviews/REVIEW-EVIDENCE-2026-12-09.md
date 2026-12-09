# ml-monthly-retrain - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x138, http_404_410 x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `46579478199`  conclusion: `success`  duration: `2550.0s`  branch: `a6af9f096758`
- workflow file: `.github/workflows/ml-monthly-retrain.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `BY_DESIGN`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 138 |
| http_404_410 | 2 |
| error_line | 200 |

### http_401_403
    2026-12-01T05:34:15.5900084Z [external] OI fetch failed for BTCUSDT (all sources): 403 Client Error: Forbidden for url: https://api.bybit.com/v5/market/tickers?category=linear&symbol=BTCUSDT
    2026-12-01T05:34:15.5904659Z [external] OI fetch failed for ETHUSDT (all sources): 403 Client Error: Forbidden for url: https://api.bybit.com/v5/market/tickers?category=linear&symbol=ETHUSDT

### http_404_410
    2026-12-01T05:35:47.6438669Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: THE1-USD"}}}
    2026-12-01T05:37:56.1023382Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: THE1-USD"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (4290 lines) from `runs/ml-monthly-retrain/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
