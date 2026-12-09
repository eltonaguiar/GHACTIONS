# workflow-lint - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded failure

## Run under review

- run id: `48174283757`  conclusion: `failure`  duration: `0.0s`  branch: ``
- workflow file: `.github/workflows/workflow-lint.yml`  triggers: `pull_request, push, workflow_dispatch`  category: `main`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `failure`, which on its own would mark this workflow green. The log agrees with it - no failure marker was found.

## Log evidence

| class | occurrences |
|---|---|

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 40 (10436 lines) from `runs/workflow-lint/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
