# fx-cost-overlap - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x2

## Run under review

- run id: `48100804769`  conclusion: `success`  duration: `396.0s`  branch: `6a064ff1b1c0`
- workflow file: `.github/workflows/fx-cost-overlap.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 2 |

### module_not_found
    2026-12-08T15:11:03.9250094Z WARNING: strategy chain did NOT complete: CHAIN_FAILED - ModuleNotFoundError("No module named 'tools.fx_meanrev_research'")
    2026-12-08T16:07:27.5213387Z WARNING: strategy chain did NOT complete: CHAIN_FAILED - ModuleNotFoundError("No module named 'tools.fx_meanrev_research'")

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 6 (1605 lines) from `runs/fx-cost-overlap/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
