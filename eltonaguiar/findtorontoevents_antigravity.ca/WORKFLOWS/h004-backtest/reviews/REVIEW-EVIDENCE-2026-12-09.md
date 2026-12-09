# h004-backtest - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47764827921`  conclusion: `success`  duration: `124.0s`  branch: `7f3c6df7430e`
- workflow file: `.github/workflows/h004-backtest.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 1 |

### http_404_410
    2026-12-07T06:36:14.9259779Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: UHN"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (674 lines) from `runs/h004-backtest/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
