# portfolio-trackers - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x6 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48169770491`  conclusion: `success`  duration: `232.0s`  branch: `d07d2dff981e`
- workflow file: `.github/workflows/portfolio-trackers.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 6 |

### timeout
    2026-12-08T19:26:46.9739048Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T19:29:21.1197915Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 25 (7482 lines) from `runs/portfolio-trackers/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
