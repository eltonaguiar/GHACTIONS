# regime-terminal - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x2, timeout x7 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48173646198`  conclusion: `success`  duration: `187.0s`  branch: `016da824928f`
- workflow file: `.github/workflows/regime-terminal.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `RED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 2 |
| timeout | 7 |

### http_401_403
    2026-12-08T13:17:16.9741751Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 280
    2026-12-08T21:40:45.1455113Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID EC5

### timeout
    2026-12-08T15:31:28.3228457Z ##[error]The action 'Commit regime state data' has timed out after 5 minutes.
    2026-12-08T18:59:04.3234876Z ##[error]The action 'Commit regime state data' has timed out after 5 minutes.

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 34 (19893 lines) from `runs/regime-terminal/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
