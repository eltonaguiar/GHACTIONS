# ml-monthly-retrain.yml

Workflow file: `.github/workflows/ml-monthly-retrain.yml`

## Runs (latest 2)

| run_id | event | status | conclusion | created_at |
|---|---|---|---|---|---|
| 46579478199 | schedule | completed | success | 2026-12-01T04:57:37Z |
| 45783193800 | workflow_dispatch | completed | success | 2026-11-26T08:26:37Z |

## Findings

- [high] http_401_403: 2026-12-01T05:34:15.5900084Z [external] OI fetch failed for BTCUSDT (all sources): 403 Client Error: Forbidden for url: https://api.bybit.com/v5/market/tickers?
- [high] http_401_403: 2026-12-01T05:34:15.5904659Z [external] OI fetch failed for ETHUSDT (all sources): 403 Client Error: Forbidden for url: https://api.bybit.com/v5/market/tickers?
- [high] http_401_403: 2026-12-01T05:34:15.5910050Z [external] OI fetch failed for BNBUSDT (all sources): 403 Client Error: Forbidden for url: https://api.bybit.com/v5/market/tickers?
- [medium] http_404: 2026-12-01T05:35:47.6438669Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: THE1-USD"}}}
- [medium] http_404: 2026-12-01T05:37:56.1023382Z HTTP Error 404: {"quoteSummary":{"result":null,"error":{"code":"Not Found","description":"Quote not found for symbol: THE1-USD"}}}

_reviewed snapshot 2026-12-08_