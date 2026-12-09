# test-portfolios - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x4, timeout x6 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48164151588`  conclusion: `success`  duration: `44.0s`  branch: `bef9b12a3a28`
- workflow file: `.github/workflows/test-portfolios.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 4 |
| timeout | 6 |

### rate_limited
    2026-12-08T12:28:09.1762178Z  .../hindsight/evaluations/20261208T101924Z.json    |  429 +++++
    2026-12-08T12:28:09.1762865Z  .../hindsight/evaluations/20261208T111749Z.json    |  429 +++++

### timeout
    2026-12-08T22:28:02.2016540Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T22:30:38.2810422Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 21 (6156 lines) from `runs/test-portfolios/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
