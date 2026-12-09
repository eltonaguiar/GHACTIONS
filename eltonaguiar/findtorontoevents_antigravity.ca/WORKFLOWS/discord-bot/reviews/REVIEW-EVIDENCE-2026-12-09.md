# discord-bot - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded cancelled

## Run under review

- run id: `48058483743`  conclusion: `cancelled`  duration: `15900.0s`  branch: `2ce1344146e0`
- workflow file: `.github/workflows/discord-bot.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `BY_DESIGN`

## What the conclusion says vs what the log shows

The conclusion is `cancelled`, which on its own would mark this workflow green. The log agrees with it - no failure marker was found.

## Log evidence

| class | occurrences |
|---|---|

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 10 (2440 lines) from `runs/discord-bot/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
