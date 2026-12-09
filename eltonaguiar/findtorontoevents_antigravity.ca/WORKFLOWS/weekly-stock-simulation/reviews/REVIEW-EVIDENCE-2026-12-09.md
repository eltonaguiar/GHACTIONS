# weekly-stock-simulation - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded never in sample

## Run under review

- run id: `None`  conclusion: `never in sample`  duration: `Nones`  branch: `?`
- workflow file: `.github/workflows/weekly-stock-simulation.yml.disabled`  triggers: `schedule, workflow_dispatch`  category: `residue`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `never in sample`, which on its own would mark this workflow green. The log agrees with it - no failure marker was found.

## Log evidence

| class | occurrences |
|---|---|

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 5 (35 lines) from `runs/weekly-stock-simulation/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
