# runner-smoke-test-linux - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x1

## Run under review

- run id: `45907858271`  conclusion: `success`  duration: `7.0s`  branch: `1ebee1e48423`
- workflow file: `.github/workflows/runner-smoke-test-linux.yml`  triggers: `workflow_dispatch`  category: `dispatch`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 1 |

### module_not_found
    2026-11-26T22:56:10.5510346Z   lightgbm   MISSING (ModuleNotFoundError)

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 2 (94 lines) from `runs/runner-smoke-test-linux/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
