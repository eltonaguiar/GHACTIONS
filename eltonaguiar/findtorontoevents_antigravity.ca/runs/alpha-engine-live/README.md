# alpha-engine-live.yml

Workflow file: `.github/workflows/alpha-engine-live.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 48153850394 | schedule | completed | success | 2026-12-08T20:26:49Z |
| 48130914855 | schedule | completed | success | 2026-12-08T18:30:00Z |

## Findings

- [high] http_401_403: 2026-12-07T22:42:37.3469305Z   [RIDER KLINES] CryptoCompare failed for AMD: HTTP Error 401: Unauthorized
- [high] http_401_403: 2026-12-07T22:42:37.3471249Z   [RIDER KLINES] CryptoCompare failed for AMD: HTTP Error 401: Unauthorized
- [high] http_401_403: 2026-12-07T22:49:48.5530134Z   [coinmetrics] cm_btc failed (2/3): 403 Client Error: Forbidden for url: https://community***api.coinmetrics.io/v4/timeseries/asse
- [medium] rate_limited: 2026-12-07T22:50:05.9387548Z Google Trends fetch failed: HTTP Error 429: unknown
- [medium] rate_limited: 2026-12-07T22:54:02.2311712Z   [market_modifiers] supply_dogecoin fetch failed: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api/v3/co
- [medium] rate_limited: 2026-12-07T22:54:02.2313706Z   [market_modifiers] supply_render***token fetch failed: 429 Client Error: Too Many Requests for url: https://api.coingecko.com/api
- [medium] http_404: 2026-12-07T22:29:26.5135857Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: ZRO1***USD"}}
- [medium] http_404: 2026-12-07T22:54:35.3920907Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: WDRW"}}}
- [medium] http_404: 2026-12-07T22:28:38.4704301Z 2026***12***07 22:28:38,470 *** WARNING *** Failed to fetch https://blockchain.info/q/hashrate: 404 Client Error: Not Found for url
- [high] module_not_found: 2026-12-07T22:38:56.8369037Z fredapi failed for DTWEXBGS: No module named 'fredapi'
- [high] module_not_found: 2026-12-07T22:38:56.8376739Z pandas_datareader failed for DTWEXBGS: No module named 'pandas_datareader'
- [high] module_not_found: 2026-12-07T22:39:27.1424374Z fredapi failed for DGS10: No module named 'fredapi'
- ... +107 more

_reviewed snapshot 2026-12-08_