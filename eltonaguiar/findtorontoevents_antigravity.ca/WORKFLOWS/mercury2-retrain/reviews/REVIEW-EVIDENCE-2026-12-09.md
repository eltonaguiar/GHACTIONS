# mercury2-retrain - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains rate_limited x1, timeout x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47599266309`  conclusion: `success`  duration: `954.0s`  branch: `ff854d977f1c`
- workflow file: `.github/workflows/mercury2-retrain.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| rate_limited | 1 |
| timeout | 1 |

### rate_limited
    2026-12-06T02:42:58.4301808Z 2026-12-06 02:42:58,429   Fetching BCHUSDT...

### timeout
    2026-12-06T02:54:14.0938023Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (596 lines) from `runs/mercury2-retrain/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
