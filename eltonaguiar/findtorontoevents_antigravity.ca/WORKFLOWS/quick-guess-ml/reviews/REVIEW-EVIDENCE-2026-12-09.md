# quick-guess-ml - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48174668100`  conclusion: `success`  duration: `121.0s`  branch: `1027d1f804de`
- workflow file: `.github/workflows/quick-guess-ml.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 2 |

### http_401_403
    2026-12-08T13:20:55.7987271Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 7C1
    2026-12-08T21:21:38.3589002Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 840

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 22 (7052 lines) from `runs/quick-guess-ml/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
