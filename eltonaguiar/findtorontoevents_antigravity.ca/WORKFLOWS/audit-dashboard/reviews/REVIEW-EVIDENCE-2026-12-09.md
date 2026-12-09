# audit-dashboard - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x70, missing_file x1, http_401_403 x17, http_404_410 x47, rate_limited x28, timeout x200, traceback x12

## Run under review

- run id: `48128876395`  conclusion: `success`  duration: `6615.0s`  branch: `6bd655bf4c31`
- workflow file: `.github/workflows/audit-dashboard.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `RED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 70 |
| missing_file | 1 |
| http_401_403 | 17 |
| http_404_410 | 47 |
| rate_limited | 28 |
| timeout | 200 |
| traceback | 12 |
| error_line | 200 |

### module_not_found
    2026-12-07T15:25:15.3286580Z 2026-12-07 15:25:15,328 [WARNING] combined_confidence: DXY regime fetch failed (No module named 'yfinance') — gate disabled
    2026-12-07T15:58:46.7954791Z [gatekeeper] ab_router import failed — A/B disabled: ModuleNotFoundError("No module named 'ml_gatekeeper'")

### missing_file
    2026-12-08T18:05:31.4170876Z [notice] audit_dashboard/data/dashboard_data.json: cannot read audit_dashboard/data/dashboard_data.json: [Errno 2] No such file or directory: 'audit_dashboard/data/dashboa

### http_401_403
    2026-12-07T15:25:20.0949060Z 2026-12-07T15:25:20 [WARNING] CryptoCompare failed: HTTP Error 401: Unauthorized
    2026-12-08T07:25:48.2453627Z 2026-12-08T07:25:48 [WARNING] CryptoCompare failed: HTTP Error 401: Unauthorized

### http_404_410
    2026-12-07T15:23:46.8928511Z 2026-12-07 15:23:46,892 WARNING HTTP 410 for https://data-api.polymarket.com/positions?user=0x7875b62d93522284742de2bd49c2729ac477e0ef&sizeThreshold=100&sortBy=CURRENT&lim
    2026-12-07T15:23:46.9103635Z 2026-12-07 15:23:46,910 WARNING HTTP 410 for https://data-api.polymarket.com/positions?user=0x9bbf8abf929eddbb4da10535cf4c02db33f4c59f&sizeThreshold=100&sortBy=CURRENT&lim

### rate_limited
    2026-12-07T15:22:28.3970055Z 2026-12-07 15:22:28,396 [WARNING] HTTP 429 fetching https://api.elections.kalshi.com/trade-api/v2/events?status=open&series_ticker=KXGOOGL&limit=100: Too Many Requests
    2026-12-07T16:03:30.9097336Z baseline_FOREX              FOREX      323   23.5   0.429   0.394  -0.1762 |   65   21.5   0.349

### timeout
    2026-12-07T15:45:37.2056696Z [36;1m        return (name, 1, "", "Timed out after 120s")[0m
    2026-12-07T16:04:09.3256842Z 2026-12-07T16:04:09 [INFO]   Kill list gate: removed 109 picks from 766 killed strategies

### traceback
    2026-12-07T15:58:00.8801053Z Traceback (most recent call last):
    2026-12-07T15:58:23.4156320Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 9 (94574 lines) from `runs/audit-dashboard/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
