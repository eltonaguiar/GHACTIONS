# top-gainers-scan - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x8 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48143989333`  conclusion: `success`  duration: `50.0s`  branch: `efc6893f7b60`
- workflow file: `.github/workflows/top-gainers-scan.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 8 |
| error_line | 200 |

### http_404_410
    2026-12-07T18:38:53.8122298Z 18:38:53 [ERROR] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: VERB"}}}
    2026-12-08T14:38:07.7559878Z 14:38:07 [ERROR] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: VERB"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 17 (4690 lines) from `runs/top-gainers-scan/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
