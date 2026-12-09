# multi-asset-scanner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x50 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48174568320`  conclusion: `success`  duration: `142.0s`  branch: `e55e77a1c5a2`
- workflow file: `.github/workflows/multi-asset-scanner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 50 |

### http_404_410
    2026-12-07T18:47:03.9433422Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: FDAX=F"}}}
    2026-12-07T18:47:05.5568961Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: FDAX=F"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 27 (23510 lines) from `runs/multi-asset-scanner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
