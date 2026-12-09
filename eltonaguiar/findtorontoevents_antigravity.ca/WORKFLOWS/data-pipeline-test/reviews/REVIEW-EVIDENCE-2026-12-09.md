# data-pipeline-test - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x20 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48128431309`  conclusion: `success`  duration: `246.0s`  branch: `faf3fb06acb9`
- workflow file: `.github/workflows/data-pipeline-test.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 20 |
| error_line | 12 |

### http_401_403
    2026-12-08T12:21:33.5301169Z WARNING:data_fetcher_enhanced:bybit: Attempt 1 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403 Forbidden {
    2026-12-08T12:21:36.6381772Z WARNING:data_fetcher_enhanced:bybit: Attempt 2 failed: bybit GET https://api.bybit.com/v5/market/instruments-info?category=spot 403 Forbidden {

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 6 (1124 lines) from `runs/data-pipeline-test/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
