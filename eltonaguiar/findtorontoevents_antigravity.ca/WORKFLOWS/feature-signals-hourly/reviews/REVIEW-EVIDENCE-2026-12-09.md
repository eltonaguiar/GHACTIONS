# feature-signals-hourly - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x2 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48106629431`  conclusion: `success`  duration: `146.0s`  branch: `ab81fb82cff8`
- workflow file: `.github/workflows/feature-signals-hourly.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 2 |
| error_line | 1 |

### http_404_410
    2026-12-08T16:31:02.6192520Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: ZWM27.CBT"}}}
    2026-12-08T16:31:10.4944847Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: ZSM27.CBT"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 5 (358 lines) from `runs/feature-signals-hourly/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
