# Badge batch 146 - data-pipeline-test

- **Verdict:** GREEN_VERIFIED (caveated)
- **Run:** [52693865922](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52693865922) (latest completed success from this workflow's OWN runs endpoint, branch main)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (batch 146)
- **Method:** run id resolved from this workflow's own `runs?branch=main&per_page=1` endpoint; log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52693865922/logs`; every quoted line below is asserted programmatically as a verbatim substring of the raw runtime log (source echoes rejected).

## Mechanism

Installs deps and runs tools/data_pipeline_healthcheck.py against BTC/USDT, ETH/USDT and EUR/USD, then commits results.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-30T06:24:41.8738412Z OK BTC/USDT: 300 rows
2026-12-30T06:24:41.8738702Z OK ETH/USDT: 300 rows
2026-12-30T06:24:41.8738964Z OK EUR/USD: 41 rows
2026-12-30T06:22:52.5952498Z ERROR:data_fetcher_enhanced:binance: All 5 attempts failed
2026-12-30T06:24:51.9005099Z Pushed successfully on attempt 1
```

## Caveat

The green is fallback-only: Binance primary is 451-blocked from the runner ("Service unavailable from a restricted location") on every symbol, AlphaVantage returned "premium endpoint" 5x, and EUR/USD only gets daily rows (41). okx and frankfurter carry the run.

## What the next run must show

Whether the primary feeds recover, or the healthcheck should assert fallback usage explicitly instead of silently passing on it.
