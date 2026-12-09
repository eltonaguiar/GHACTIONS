# alpha-engine-daily-picks - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x32 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47932538827`  conclusion: `success`  duration: `142.0s`  branch: `1f5ed8cde7e3`
- workflow file: `.github/workflows/alpha-engine-daily-picks.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 32 |
| error_line | 62 |

### http_404_410
    2026-12-04T22:18:47.2055982Z 22:18:47 [ERROR] yfinance: HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: DX-Y.N"}}}
    2026-12-04T22:18:48.1788826Z 22:18:48 [ERROR] yfinance: HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: DX-Y.N"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 5 (5096 lines) from `runs/alpha-engine-daily-picks/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
