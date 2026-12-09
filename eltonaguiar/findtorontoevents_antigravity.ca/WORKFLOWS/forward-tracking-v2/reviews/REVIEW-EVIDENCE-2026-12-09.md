# forward-tracking-v2 - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x48, rate_limited x17 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48166051460`  conclusion: `success`  duration: `143.0s`  branch: `293408635f39`
- workflow file: `.github/workflows/forward-tracking-v2.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 48 |
| rate_limited | 17 |
| error_line | 200 |

### http_404_410
    2026-12-07T17:31:30.3958507Z 2026-12-07 17:31:30,395 - yfinance - ERROR - HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: ZW=F-USD
    2026-12-07T17:31:45.6257616Z 2026-12-07 17:31:45,625 - yfinance - ERROR - HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: ZW=F-USD

### rate_limited
    2026-12-07T18:34:54.4297572Z 2026-12-07 18:34:54,429 - __main__ - INFO - Resolved signal genome_mutations_1796668461.488368: sl_hit at 2.28
    2026-12-07T19:40:07.4301865Z 2026-12-07 19:40:07,429 - yfinance - ERROR - $ZS=F-USD: No data found, symbol may be delisted

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 23 (17021 lines) from `runs/forward-tracking-v2/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
