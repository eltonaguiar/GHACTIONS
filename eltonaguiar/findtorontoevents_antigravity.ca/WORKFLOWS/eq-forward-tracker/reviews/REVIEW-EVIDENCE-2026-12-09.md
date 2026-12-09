# eq-forward-tracker - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded cancelled; failed steps: ['track / Replay rules, fill panel, emit forward observations -> failure']

## Run under review

- run id: `48168566690`  conclusion: `cancelled`  duration: `1519.0s`  branch: `7d0c9e3bf444`
- workflow file: `.github/workflows/eq-forward-tracker.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `cancelled`, which on its own would mark this workflow green. The log agrees with it - no failure marker was found.

## Log evidence

| class | occurrences |
|---|---|

## Failed steps

- track / Replay rules, fill panel, emit forward observations -> failure

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 5 (1273 lines) from `runs/eq-forward-tracker/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
