# portfolio-tracker - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48173928241`  conclusion: `success`  duration: `51.0s`  branch: `d126eb9bd8ae`
- workflow file: `.github/workflows/portfolio-tracker.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 2 |
| error_line | 200 |

### timeout
    2026-12-08T15:17:36.1484127Z   FATAL: deepen fetch timed out after 90s — shallow repo cannot rebase
    2026-12-08T15:19:06.3431083Z Rebase failed or timed out, aborting rebase and trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 22 (14336 lines) from `runs/portfolio-tracker/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
