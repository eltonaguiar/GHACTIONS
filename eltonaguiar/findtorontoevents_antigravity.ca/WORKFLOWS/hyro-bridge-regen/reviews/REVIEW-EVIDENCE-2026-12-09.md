# hyro-bridge-regen - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x2, missing_file x1

## Run under review

- run id: `47994965620`  conclusion: `success`  duration: `64.0s`  branch: `8822ac43b4e8`
- workflow file: `.github/workflows/hyro-bridge-regen.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 2 |
| missing_file | 1 |

### module_not_found
    2026-12-08T05:32:18.9492324Z [36;1m# ModuleNotFoundError; hyro_quan_bridge.json was 20 days stale.[0m
    2026-12-08T05:32:28.9023093Z Hoffman variations unavailable: No module named 'yfinance'

### missing_file
    2026-12-08T05:32:28.0333098Z [36;1mexcept FileNotFoundError:[0m

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 3 (421 lines) from `runs/hyro-bridge-regen/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
