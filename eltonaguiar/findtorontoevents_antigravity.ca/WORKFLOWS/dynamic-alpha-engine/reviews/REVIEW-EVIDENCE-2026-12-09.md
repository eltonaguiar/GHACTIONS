# dynamic-alpha-engine - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x156, missing_file x14, http_401_403 x57, http_404_410 x10, rate_limited x138, timeout x168

## Run under review

- run id: `48153880280`  conclusion: `success`  duration: `2218.0s`  branch: `96a0b2019772`
- workflow file: `.github/workflows/dynamic-alpha-engine.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `COST_DEFECT`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 156 |
| missing_file | 14 |
| http_401_403 | 57 |
| http_404_410 | 10 |
| rate_limited | 138 |
| timeout | 168 |
| error_line | 200 |

### module_not_found
    2026-12-07T16:41:35.3202238Z fredapi failed for DTWEXBGS: No module named 'fredapi'
    2026-12-07T16:41:35.3207922Z pandas_datareader failed for DTWEXBGS: No module named 'pandas_datareader'

### missing_file
    2026-12-07T16:56:01.4641646Z   [INVERSE_LOSER] Failed (non-fatal): [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_trail
    2026-12-07T19:00:26.7723729Z   [INVERSE_LOSER] Failed (non-fatal): [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_trail

### http_401_403
    2026-12-07T16:32:18.0417524Z Bybit unreachable from this host (HTTP 403) on /v5/market/open-interest — no derivatives fallback for the rest of this run (set COINALYZE_API_KEY to get open interest / fu
    2026-12-07T16:45:05.3334886Z   [RIDER KLINES] CryptoCompare failed for AMD: HTTP Error 401: Unauthorized

### http_404_410
    2026-12-07T16:31:54.8477029Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: THE1-USD"}}}
    2026-12-07T20:29:04.8076120Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: THE1-USD"}}}

### rate_limited
    2026-12-07T16:53:47.4105680Z Google Trends fetch failed: HTTP Error 429: unknown
    2026-12-07T16:56:01.4661587Z   [market_modifiers] supply_solana fetch failed: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3/coins/solana?localization=false&tickers=fals

### timeout
    2026-12-07T16:45:05.3307756Z   [SHADOW] Resolved 4 blocked signals: 4 saved us, 0 killed alpha
    2026-12-07T16:53:33.3944525Z   [nc_quality_gate] blocked=39, vix_adj=0, killed=0

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 34 (31042 lines) from `runs/dynamic-alpha-engine/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
