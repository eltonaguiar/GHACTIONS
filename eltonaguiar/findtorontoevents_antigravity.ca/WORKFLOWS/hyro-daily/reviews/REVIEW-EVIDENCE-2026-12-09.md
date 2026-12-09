# hyro-daily - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x1

## Run under review

- run id: `48066859280`  conclusion: `success`  duration: `262.0s`  branch: `78078dfdb901`
- workflow file: `.github/workflows/hyro-daily.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `SILENT_FAILURE`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 1 |

### module_not_found
    2026-12-08T13:08:40.4584633Z   prop_challenge_gate skipped: No module named 'alpha_engine'

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 3 (362 lines) from `runs/hyro-daily/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
