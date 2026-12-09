# gha-workflow-census - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48129736075`  conclusion: `success`  duration: `66.0s`  branch: `3732bc675206`
- workflow file: `.github/workflows/gha-workflow-census.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 2 |

### rate_limited
    2026-12-08T18:25:06.9699517Z  .../hindsight/evaluations/20261208T162108Z.json    |  429 +++++
    2026-12-08T18:25:06.9700184Z  .../hindsight/evaluations/20261208T171758Z.json    |  429 +++++

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 6 (825 lines) from `runs/gha-workflow-census/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
