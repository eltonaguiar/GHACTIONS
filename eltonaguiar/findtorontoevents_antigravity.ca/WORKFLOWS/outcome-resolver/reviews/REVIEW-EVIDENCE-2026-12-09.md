# outcome-resolver - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x1, http_404_410 x32, timeout x16 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48169334907`  conclusion: `success`  duration: `405.0s`  branch: `cf00acae8b9f`
- workflow file: `.github/workflows/outcome-resolver.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 1 |
| http_404_410 | 32 |
| timeout | 16 |
| error_line | 32 |

### http_401_403
    2026-12-08T12:54:10.1861964Z ##[warning]Token preflight bypassed (HTTP 403: API rate limit exceeded for user ID 38769710. If you reach out to GitHub Support for help, please include the request ID 646

### http_404_410
    2026-12-07T17:52:39.0316407Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: XAUUSD"}}}
    2026-12-07T17:52:39.7390410Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: XAUUSD"}}}

### timeout
    2026-12-07T17:54:42.2193985Z ##[warning]Post-commit backfill summary query unavailable ((2013, 'Lost connection to MySQL server during query (timed out)')); falling back to the information_schema esti
    2026-12-07T18:54:26.5174047Z ##[warning]Post-commit backfill summary query unavailable ((2013, 'Lost connection to MySQL server during query (timed out)')); falling back to the information_schema esti

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 24 (14006 lines) from `runs/outcome-resolver/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
