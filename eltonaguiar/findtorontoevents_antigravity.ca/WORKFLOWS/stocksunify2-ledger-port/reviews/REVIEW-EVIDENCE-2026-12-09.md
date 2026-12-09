# stocksunify2-ledger-port - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x1, http_404_410 x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48165250113`  conclusion: `success`  duration: `80.0s`  branch: `2c4ffdcc55c9`
- workflow file: `.github/workflows/stocksunify2-ledger-port.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 1 |
| http_404_410 | 1 |

### http_401_403
    2026-12-08T21:27:54.9528516Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID C7E

### http_404_410
    Not Found

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 6 (1100 lines) from `runs/stocksunify2-ledger-port/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
