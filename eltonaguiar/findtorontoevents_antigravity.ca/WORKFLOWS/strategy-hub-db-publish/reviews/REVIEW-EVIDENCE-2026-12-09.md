# strategy-hub-db-publish - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x10, rate_limited x15 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48165453784`  conclusion: `success`  duration: `166.0s`  branch: `837d2e4b2b5c`
- workflow file: `.github/workflows/strategy-hub-db-publish.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 10 |
| rate_limited | 15 |

### http_404_410
    2026-12-07T17:29:14.2251144Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: EURUSD"}}}
    2026-12-07T17:29:14.6574855Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: GBPUSD"}}}

### rate_limited
    2026-12-07T17:29:19.6407003Z oos hy_oas_gate                        is  -0.429% (n= 70) -> oos  -0.219% (n= 47, cluster t=-0.72) OOS_FAILS
    2026-12-07T18:33:08.8672113Z oos hy_oas_gate                        is  -0.429% (n= 70) -> oos  -0.219% (n= 47, cluster t=-0.72) OOS_FAILS

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 23 (9121 lines) from `runs/strategy-hub-db-publish/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
