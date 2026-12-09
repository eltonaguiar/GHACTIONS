# prediction-quality-tracker - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains missing_file x15

## Run under review

- run id: `48167541184`  conclusion: `success`  duration: `51.0s`  branch: `85bdf2eb8489`
- workflow file: `.github/workflows/prediction-quality-tracker.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| missing_file | 15 |

### missing_file
    2026-12-07T17:39:04.9093631Z 2026-12-07 17:39:04 [PredictionQuality] WARNING Could not load /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/strong
    2026-12-07T18:40:39.7909341Z 2026-12-07 18:40:39 [PredictionQuality] WARNING Could not load /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/strong

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 23 (5779 lines) from `runs/prediction-quality-tracker/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
