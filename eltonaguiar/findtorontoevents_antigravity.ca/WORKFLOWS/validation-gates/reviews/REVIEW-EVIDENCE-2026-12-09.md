# validation-gates - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x200, missing_file x2, traceback x1

## Run under review

- run id: `48171012387`  conclusion: `success`  duration: `152.0s`  branch: `5abeb3bbf254`
- workflow file: `.github/workflows/validation-gates.yml`  triggers: `pull_request, push, workflow_dispatch`  category: `main`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 200 |
| missing_file | 2 |
| traceback | 1 |
| error_line | 109 |

### module_not_found
    2026-12-07T09:01:37.8735453Z 2026-12-07T09:01:37 [INFO] fredapi failed for DTWEXBGS: No module named 'fredapi'
    2026-12-07T09:01:37.8742759Z 2026-12-07T09:01:37 [INFO] pandas_datareader failed for DTWEXBGS: No module named 'pandas_datareader'

### missing_file
    2026-12-08T12:46:11.4497824Z     raise FileNotFoundError(f"dashboard_data.json not found at {DATA_PATH}")
    2026-12-08T12:46:11.4498505Z FileNotFoundError: dashboard_data.json not found at /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/dashboard_data

### traceback
    2026-12-08T12:46:11.4486565Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 41 (15254 lines) from `runs/validation-gates/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
