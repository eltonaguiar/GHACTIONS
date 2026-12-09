# alpha-engine-fast - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x200, missing_file x18, http_401_403 x76, http_404_410 x13, rate_limited x56, timeout x118

## Run under review

- run id: `48162407532`  conclusion: `success`  duration: `2118.0s`  branch: `a9bac47f0b0f`
- workflow file: `.github/workflows/alpha-engine-fast.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `GREEN_VERIFIED`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 200 |
| missing_file | 18 |
| http_401_403 | 76 |
| http_404_410 | 13 |
| rate_limited | 56 |
| timeout | 118 |
| error_line | 200 |

### module_not_found
    2026-12-07T17:33:33.9348047Z fredapi failed for DTWEXBGS: No module named 'fredapi'
    2026-12-07T17:33:33.9352451Z pandas_datareader failed for DTWEXBGS: No module named 'pandas_datareader'

### missing_file
    2026-12-07T17:46:05.5538696Z   [INVERSE_LOSER] Failed (non-fatal): [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_trail
    2026-12-07T18:45:50.8015674Z   [INVERSE_LOSER] Failed (non-fatal): [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_trail

### http_401_403
    2026-12-07T17:24:36.0515951Z Bybit unreachable from this host (HTTP 403) on /v5/market/open-interest — no derivatives fallback for the rest of this run (set COINALYZE_API_KEY to get open interest / fu
    2026-12-07T17:36:55.9401826Z   [RIDER KLINES] CryptoCompare failed for AMD: HTTP Error 401: Unauthorized

### http_404_410
    2026-12-07T17:24:13.4524850Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: ZRO1-USD"}}}
    2026-12-07T18:17:37.2409974Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: ZRO1-USD"}}}

### rate_limited
    2026-12-07T17:43:14.6361999Z     [okx_consensus] API error https://fapi1.binance.com/futures/data/globalLongShortAccountRatio: 429 Client Error: Too Many Requests for url: https://fapi1.binance.com/fu
    2026-12-07T17:43:14.6364169Z     [okx_consensus] API error https://fapi2.binance.com/futures/data/globalLongShortAccountRatio: 429 Client Error: Too Many Requests for url: https://fapi2.binance.com/fu

### timeout
    2026-12-07T17:13:36.3693558Z ##[warning]Failed to restore: The operation was aborted.
    2026-12-07T17:36:55.9366324Z   [SHADOW] Resolved 5 blocked signals: 5 saved us, 0 killed alpha

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 24 (34513 lines) from `runs/alpha-engine-fast/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
