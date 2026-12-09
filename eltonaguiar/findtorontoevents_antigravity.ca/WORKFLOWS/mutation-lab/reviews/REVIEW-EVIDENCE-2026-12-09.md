# mutation-lab - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x6, timeout x2

## Run under review

- run id: `48169575440`  conclusion: `success`  duration: `390.0s`  branch: `d816560fed4e`
- workflow file: `.github/workflows/mutation-lab.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 6 |
| timeout | 2 |

### module_not_found
    2026-12-07T15:41:33.9460594Z 2026-12-07 15:41:33,945 - genome.mutation_lab.super_mutations - WARNING - Could not import shared.indicators: No module named 'shared'
    2026-12-08T12:44:57.1448745Z 2026-12-08 12:44:57,144 - genome.mutation_lab.super_mutations - WARNING - Could not import shared.indicators: No module named 'shared'

### timeout
    2026-12-08T18:44:27.1089942Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T18:47:00.9475359Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 122 (26513 lines) from `runs/mutation-lab/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
