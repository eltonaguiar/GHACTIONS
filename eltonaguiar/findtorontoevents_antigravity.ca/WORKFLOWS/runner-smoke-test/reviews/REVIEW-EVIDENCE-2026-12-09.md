# runner-smoke-test - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `45893540982`  conclusion: `success`  duration: `51.0s`  branch: `641c2397a71e`
- workflow file: `.github/workflows/runner-smoke-test.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 1 |

### rate_limited
    2026-11-26T20:47:28.8044908Z Updating files:  17% (429/2521)

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (324 lines) from `runs/runner-smoke-test/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
