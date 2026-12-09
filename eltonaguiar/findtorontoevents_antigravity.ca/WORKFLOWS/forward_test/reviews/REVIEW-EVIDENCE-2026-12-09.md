# forward_test - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48157095897`  conclusion: `success`  duration: `61.0s`  branch: `209f4a774a4f`
- workflow file: `.github/workflows/forward_test.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 1 |

### rate_limited
    2026-12-07T12:46:19.0402558Z        In-sample: 700T 42.7% WR | OOS: 453T 38.4% WR (avg -0.429%)

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 10 (5000 lines) from `runs/forward_test/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
