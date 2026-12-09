# ml-battleground-retrain - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x2

## Run under review

- run id: `47987054565`  conclusion: `success`  duration: `94.0s`  branch: `09b3f540db0f`
- workflow file: `.github/workflows/ml-battleground-retrain.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 2 |

### missing_file
    2026-12-08T04:31:38.9180845Z warning: could not open directory 'ml_battleground/system_a_filter/models/': No such file or directory
    2026-12-08T04:31:38.9354476Z warning: could not open directory 'ml_battleground/system_b_regime/models/': No such file or directory

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 3 (534 lines) from `runs/ml-battleground-retrain/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
