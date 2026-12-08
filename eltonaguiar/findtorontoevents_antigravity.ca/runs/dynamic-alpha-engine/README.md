# dynamic-alpha-engine.yml

Workflow file: `.github/workflows/dynamic-alpha-engine.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48153880280 | schedule | completed | success | 2026-12-08T20:26:58Z |
| 48130951068 | schedule | completed | success | 2026-12-08T18:30:11Z |

## Findings

- [high] http_401_403: 2026-12-08T20:56:47.4870072Z   [coinmetrics] cm_sol failed (2/3): 403 Client Error: Forbidden for url: https://community-api.coinmetrics.io/v4/timeseries/asset-
- [high] http_401_403: 2026-12-08T20:56:47.4872285Z   [coinmetrics] CIRCUIT BREAKER: disabled after 3 consecutive failures (last: 403 Client Error: Forbidden for url: https://communit
- [medium] rate_limited: 2026-12-08T20:57:10.2432441Z 2026-12-08 20:57:10,242 [google_trends_signal] Google Trends fetch failed: HTTP Error 429: unknown
- [medium] rate_limited: 2026-12-08T21:03:28.2161324Z   [market_modifiers] supply_cardano fetch failed: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3/coi
- [medium] rate_limited: 2026-12-08T21:03:28.2162087Z   [market_modifiers] supply_avalanche-2 fetch failed: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3
- [medium] http_404: 2026-12-08T20:31:13.1214533Z 2026-12-08 20:31:13,121 [yfinance] HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote 
- [high] module_not_found: 2026-12-08T20:43:42.3618851Z 2026-12-08 20:43:42,361 [alpha_engine.bond_data_fred] fredapi failed for DTWEXBGS: No module named 'fredapi'
- [high] module_not_found: 2026-12-08T20:43:42.3624247Z 2026-12-08 20:43:42,362 [alpha_engine.bond_data_fred] pandas_datareader failed for DTWEXBGS: No module named 'pandas_datareader'
- [high] module_not_found: 2026-12-08T20:44:12.3637031Z 2026-12-08 20:44:12,363 [alpha_engine.bond_data_fred] fredapi failed for DGS10: No module named 'fredapi'
- [medium] missing_file: 2026-12-08T21:00:45.1339101Z   [INVERSE_LOSER] Failed (non-fatal): [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/find
- [high] http_401_403: 2026-12-08T18:56:37.0948672Z   [coinmetrics] cm_eth failed (2/3): 403 Client Error: Forbidden for url: https://community-api.coinmetrics.io/v4/timeseries/asset-
- [high] http_401_403: 2026-12-08T18:56:37.0952032Z   [coinmetrics] CIRCUIT BREAKER: disabled after 3 consecutive failures (last: 403 Client Error: Forbidden for url: https://communit
- ... +11 more

_reviewed snapshot 2026-12-08_