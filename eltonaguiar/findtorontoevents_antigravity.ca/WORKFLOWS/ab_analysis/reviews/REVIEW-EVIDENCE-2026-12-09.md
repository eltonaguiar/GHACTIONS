# ab_analysis - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains traceback x4

## Run under review

- run id: `48168663643`  conclusion: `success`  duration: `130.0s`  branch: `fa41a9590ce2`
- workflow file: `.github/workflows/ab_analysis.yml`  triggers: `push, schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| traceback | 4 |
| error_line | 4 |

### traceback
    2026-12-08T05:26:16.1792288Z Traceback (most recent call last):
    2026-12-08T21:25:42.7541896Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 5 (2411 lines) from `runs/ab_analysis/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
