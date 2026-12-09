# alpha-engine-live - evidence review 2026-12-09

**Verdict: SILENT_FAILURE**  
**confidence HIGH** - run concluded success but the log contains module_not_found x96, missing_file x36, http_401_403 x39, http_404_410 x75, rate_limited x93, timeout x132, traceback x36

## Run under review

- run id: `48153850394`  conclusion: `success`  duration: `3347.0s`  branch: `96a0b2019772`
- workflow file: `.github/workflows/alpha-engine-live.yml`  triggers: `schedule, workflow_dispatch`  category: `scheduled`
- corpus verdict before this review: `COST_DEFECT`

## What the conclusion says vs what the log shows

The conclusion is `success`, which on its own would mark this workflow green. That is contradicted by the log.

## Log evidence

| class | occurrences |
|---|---|
| module_not_found | 96 |
| missing_file | 36 |
| http_401_403 | 39 |
| http_404_410 | 75 |
| rate_limited | 93 |
| timeout | 132 |
| traceback | 36 |
| error_line | 200 |

### module_not_found
    2026-12-07T16:41:54.5577940Z fredapi failed for DTWEXBGS: No module named 'fredapi'
    2026-12-07T16:41:54.5584046Z pandas_datareader failed for DTWEXBGS: No module named 'pandas_datareader'

### missing_file
    2026-12-07T16:55:48.1362398Z   [INVERSE_LOSER] Failed (non***fatal): [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_tra
    2026-12-07T17:02:37.7225872Z FileNotFoundError: [Errno 2] No such file or directory: 'data/active_picks.json'

### http_401_403
    2026-12-07T16:31:46.6727156Z Bybit unreachable from this host (HTTP 403) on /v5/market/open***interest — no derivatives fallback for the rest of this run (set COINALYZE_API_KEY to get open interest / 
    2026-12-07T16:45:27.6905515Z   [RIDER KLINES] CryptoCompare failed for AMD: HTTP Error 401: Unauthorized

### http_404_410
    2026-12-07T16:30:27.9787505Z 2026***12***07 16:30:27,978 *** WARNING *** Failed to fetch https://blockchain.info/q/hashrate: 404 Client Error: Not Found for url: https://blockchain.info/q/hashrate
    2026-12-07T16:57:51.8017794Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: WDRW"}}}

### rate_limited
    2026-12-07T16:53:18.1444417Z Google Trends fetch failed: HTTP Error 429: unknown
    2026-12-07T16:55:48.1385789Z   [market_modifiers] supply_solana fetch failed: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3/coins/solana?localization=false&tickers=fals

### timeout
    2026-12-07T16:45:27.6880013Z   [SHADOW] Resolved 4 blocked signals: 4 saved us, 0 killed alpha
    2026-12-07T16:53:01.1424368Z   [nc_quality_gate] blocked=39, vix_adj=0, killed=0

### traceback
    2026-12-07T17:02:37.7096785Z Traceback (most recent call last):
    2026-12-07T17:02:37.7856820Z Traceback (most recent call last):

## What to check next

fix the class named above, then confirm the marker is absent from the NEXT run's log - a green conclusion is not proof

## Provenance

- logs read: 14 (45464 lines) from `runs/alpha-engine-live/logs/`
- judged from log text, not from the run conclusion (see GHA_REVIEW_PROTOCOL.md)
