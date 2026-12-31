# alpha-weekly-validation - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x1

## Run under review

- run id: `47766413831`  conclusion: `success`  duration: `101.0s`  branch: `8a02a42dfd33`
- workflow file: `.github/workflows/alpha-weekly-validation.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 1 |

### module_not_found
    2026-12-07T06:47:49.3385072Z [rolling_wf] DB source unavailable (No module named 'pymysql'); using JSON fallback

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (526 lines) from `runs/alpha-weekly-validation/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)

## Superseded 2026-12-31

**Verdict: GREEN_VERIFIED**

The `module_not_found` marker this review flagged (`No module named 'pymysql'`) is gone. The workflow's install step now installs pymysql, and run **52241807679** (2026-12-28, schedule, main, success) logs `[rolling_wf] Loaded 6073 intrabar-honest rows from DB` and pushes its validation commit. Re-evidencing: `reviews/2026-12-31-tick-badge-batch-13-alpha-weekly-validation.md`.
