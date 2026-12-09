# picks-now-refresh - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_404_410 x200, timeout x6 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48131355873`  conclusion: `success`  duration: `1391.0s`  branch: `edd7af9711d2`
- workflow file: `.github/workflows/picks-now-refresh.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_404_410 | 200 |
| timeout | 6 |
| error_line | 200 |

### http_404_410
    2026-12-08T12:37:33.7358049Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: SPY"}}}
    2026-12-08T12:37:34.5899561Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"No fundamentals data found for symbol: IVV"}}}

### timeout
    2026-12-08T12:49:01.9557778Z Rebase failed or timed out, trying merge strategy...
    2026-12-08T12:51:38.8565489Z Rebase failed or timed out, trying merge strategy...

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 5 (2717 lines) from `runs/picks-now-refresh/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
