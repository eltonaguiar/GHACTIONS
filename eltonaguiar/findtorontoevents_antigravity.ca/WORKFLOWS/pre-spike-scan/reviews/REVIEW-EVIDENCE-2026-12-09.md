# pre-spike-scan - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x1, http_404_410 x3 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48082022565`  conclusion: `success`  duration: `68.0s`  branch: `8d4d3be93482`
- workflow file: `.github/workflows/pre-spike-scan.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 1 |
| http_404_410 | 3 |

### http_401_403
    2026-12-08T13:30:33.5330132Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 744

### http_404_410
    2026-12-08T12:35:48.2942615Z 12:35:48 [ERROR] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: MULN"}}}
    2026-12-08T13:30:22.3391545Z 13:30:22 [ERROR] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: MULN"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 5 (970 lines) from `runs/pre-spike-scan/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
