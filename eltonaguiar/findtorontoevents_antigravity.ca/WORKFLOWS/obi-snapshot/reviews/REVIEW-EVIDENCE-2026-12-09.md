# obi-snapshot - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x3 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48168255486`  conclusion: `success`  duration: `61.0s`  branch: `82ba68f23829`
- workflow file: `.github/workflows/obi-snapshot.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 3 |

### timeout
    2026-12-08T20:45:07.1286658Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T20:47:41.9318023Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 24 (6414 lines) from `runs/obi-snapshot/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
