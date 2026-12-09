# branch-large-file-dup-guard - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains timeout x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47618362785`  conclusion: `success`  duration: `751.0s`  branch: `ced8b8a283b9`
- workflow file: `.github/workflows/branch-large-file-dup-guard.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| timeout | 1 |
| error_line | 1 |

### timeout
    2026-12-06T06:32:59.3803136Z [36;1m# Scanning EVERY branch is what made this a 3h+ job that the 180m cap killed on[0m

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (1003 lines) from `runs/branch-large-file-dup-guard/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
