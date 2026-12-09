# torontoevent-rapid-validation - evidence review 2026-12-09

**Verdict: GREEN_VERIFIED**  
success and no failure marker in 6735 log lines

## Run under review

- run id: `48171489228`  conclusion: `success`  duration: `43.0s`  branch: `c7a1e169453a`
- workflow file: `.github/workflows/torontoevent-rapid-validation.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. The log agrees with it - no failure marker was found.

## Log evidence

| class | occurrences |
|---|---|
| error_line | 17 |

## What to check next

nothing owed; re-check when the workflow next changes

## Provenance

- logs read: 24 (6735 lines) from `runs/torontoevent-rapid-validation/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
