# skyrocket-detector - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48173566655`  conclusion: `success`  duration: `220.0s`  branch: `016da824928f`
- workflow file: `.github/workflows/skyrocket-detector.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 2 |

### http_401_403
    2026-12-08T13:16:45.7950007Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 104
    2026-12-08T21:18:06.0643539Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID EC3

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 20 (14244 lines) from `runs/skyrocket-detector/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
