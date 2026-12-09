# money-ready-snapshot - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48168237110`  conclusion: `success`  duration: `243.0s`  branch: `a2bafde071b6`
- workflow file: `.github/workflows/money-ready-snapshot.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `RED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 2 |

### timeout
    2026-12-08T07:00:48.4642344Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T07:03:23.3954638Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 5 (1453 lines) from `runs/money-ready-snapshot/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
