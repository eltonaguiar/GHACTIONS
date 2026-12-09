# ml-feedback-retrain - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x2

## Run under review

- run id: `48059045507`  conclusion: `success`  duration: `112.0s`  branch: `4bde95e25c55`
- workflow file: `.github/workflows/ml-feedback-retrain.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 2 |

### missing_file
    2026-12-08T12:24:35.3233112Z ##[group]Run # joblib.dump fails with FileNotFoundError on a fresh runner because
    2026-12-08T12:24:35.3233577Z [36;1m# joblib.dump fails with FileNotFoundError on a fresh runner because[0m

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 4 (548 lines) from `runs/ml-feedback-retrain/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
