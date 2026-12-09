# ml-gatekeeper-train-ab - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48145297760`  conclusion: `success`  duration: `516.0s`  branch: `f37f6d8b4830`
- workflow file: `.github/workflows/ml-gatekeeper-train-ab.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 1 |

### rate_limited
    2026-12-05T19:44:59.0809340Z   t-stat=4.429  p-value=0.0010

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 9 (4209 lines) from `runs/ml-gatekeeper-train-ab/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
