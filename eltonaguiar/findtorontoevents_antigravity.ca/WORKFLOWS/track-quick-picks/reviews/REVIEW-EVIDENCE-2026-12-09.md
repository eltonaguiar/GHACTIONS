# track-quick-picks - evidence review 2026-12-09

**Verdict: RED**  
latest run concluded never in sample

## Run under review

- run id: `None`  conclusion: `never in sample`  duration: `Nones`  branch: `?`
- workflow file: `.github/workflows/track-quick-picks.yml.disabled`  triggers: `schedule, workflow_dispatch`  category: `residue`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `never in sample`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 2 |

### http_404_410
    2026-12-04T23:58:22.9487627Z Quick Picks page: HTTP 404
    2026-12-04T23:58:22.9522224Z ##[warning]Quick Picks page returned HTTP 404

## What to check next

read the failed step's log section; the conclusion is real here, so the cause is the step, not a swallowed error

## Provenance

- logs read: 4 (144 lines) from `runs/track-quick-picks/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
