# coinglass-scanner - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence MEDIUM** - run concluded success but the log contains http_401_403 x33, http_404_410 x14, rate_limited x37 - markers only; confirm the step depends on the failing call

## Run under review

- run id: `48166879461`  conclusion: `success`  duration: `201.0s`  branch: `9cdafbcd4d8e`
- workflow file: `.github/workflows/coinglass-scanner.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| http_401_403 | 33 |
| http_404_410 | 14 |
| rate_limited | 37 |
| error_line | 29 |

### http_401_403
    2026-12-07T17:35:55.4253129Z 2026-12-07 17:35:55,424 WARNING GET https://api.bybit.com/v5/market/account-ratio returned 403 (no retry) — Forbidden
    2026-12-07T17:35:57.8108023Z 2026-12-07 17:35:57,810 WARNING GET https://api.bybit.com/v5/market/funding/history returned 403 (no retry) — Forbidden

### http_404_410
    2026-12-07T17:36:44.2726684Z 2026-12-07 17:36:44,272 WARNING GET https://data-api.binance.vision/fapi/v1/premiumIndex returned 404 (no retry) — Not Found
    2026-12-07T18:38:27.6780657Z 2026-12-07 18:38:27,677 WARNING GET https://data-api.binance.vision/fapi/v1/premiumIndex returned 404 (no retry) — Not Found

### rate_limited
    2026-12-07T17:36:25.5430535Z 2026-12-07 17:36:25,542 WARNING GET https://api.coingecko.com/api/v3/simple/price HTTP 429 (no retry)
    2026-12-07T17:36:29.8019100Z 2026-12-07 17:36:29,801 WARNING GET https://api.coingecko.com/api/v3/simple/price HTTP 429 (no retry)

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 23 (8666 lines) from `runs/coinglass-scanner/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
