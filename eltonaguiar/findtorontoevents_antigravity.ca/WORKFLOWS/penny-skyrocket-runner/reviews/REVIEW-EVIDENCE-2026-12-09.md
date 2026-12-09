# penny-skyrocket-runner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48083820849`  conclusion: `success`  duration: `62.0s`  branch: `b779e5d8e4bf`
- workflow file: `.github/workflows/penny-skyrocket-runner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 2 |

### http_404_410
    2026-12-08T14:39:09.4204902Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: NVRS"}}}
    2026-12-08T14:39:10.9608498Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: DMNI"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 3 (471 lines) from `runs/penny-skyrocket-runner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
