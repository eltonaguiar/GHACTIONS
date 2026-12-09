# full-suite-timing - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x4 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48093656645`  conclusion: `success`  duration: `390.0s`  branch: `fbf0884f76b2`
- workflow file: `.github/workflows/full-suite-timing.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 4 |

### timeout
    2026-12-08T12:54:34.1693790Z | timed out | no |
    2026-12-08T12:54:34.1982954Z | timed out | no |

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 4 (997 lines) from `runs/full-suite-timing/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
