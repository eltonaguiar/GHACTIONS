# monthly-calibrator-refit - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x1, traceback x1

## Run under review

- run id: `46601399642`  conclusion: `success`  duration: `50.0s`  branch: `ad83880fe2a0`
- workflow file: `.github/workflows/monthly-calibrator-refit.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `SILENT_FAILURE`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 1 |
| traceback | 1 |

### missing_file
    2026-12-01T07:49:09.9874376Z FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/dashboard

### traceback
    2026-12-01T07:49:09.9859237Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (358 lines) from `runs/monthly-calibrator-refit/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
