# gha-summary-report - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x5 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48160140991`  conclusion: `success`  duration: `369.0s`  branch: `6fe0e4bc00eb`
- workflow file: `.github/workflows/gha-summary-report.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 5 |

### timeout
    2026-12-08T18:58:04.8465327Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T19:04:09.0907838Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 9 (1284 lines) from `runs/gha-summary-report/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
