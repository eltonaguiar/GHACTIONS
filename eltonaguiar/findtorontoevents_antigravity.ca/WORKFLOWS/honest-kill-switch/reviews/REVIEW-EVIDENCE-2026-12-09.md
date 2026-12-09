# honest-kill-switch - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x5 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48063827033`  conclusion: `success`  duration: `40.0s`  branch: `1e5bd6d36698`
- workflow file: `.github/workflows/honest-kill-switch.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 5 |

### timeout
    2026-12-08T12:51:13.2832908Z   KILLED (47 strategies — FAIL at least one gate):
    2026-12-08T12:51:13.2887374Z   Killed:                 47

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 4 (655 lines) from `runs/honest-kill-switch/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
