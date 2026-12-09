# strategy-funnel-hourly - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x3 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48166387194`  conclusion: `success`  duration: `125.0s`  branch: `fd52bdbe315e`
- workflow file: `.github/workflows/strategy-funnel-hourly.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 3 |
| error_line | 16 |

### http_401_403
    2026-12-08T07:35:05.2396593Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID B60
    2026-12-08T13:34:49.1742229Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID A7C

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 23 (14223 lines) from `runs/strategy-funnel-hourly/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
