# mysql-stale-picks-resolver - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x1 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `47987040133`  conclusion: `success`  duration: `181.0s`  branch: `09b3f540db0f`
- workflow file: `.github/workflows/mysql-stale-picks-resolver.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 1 |
| error_line | 200 |

### http_404_410
    2026-12-08T04:31:56.1498038Z 2026-12-08T04:31:56Z [ERROR] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: USD-CHF"}}}

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 3 (1306 lines) from `runs/mysql-stale-picks-resolver/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
