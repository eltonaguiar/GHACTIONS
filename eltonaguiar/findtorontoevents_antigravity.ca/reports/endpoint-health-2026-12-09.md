> **Correction 2026-12-10T00:10Z:** the blanket claim below that the Polymarket data-api is "410 wholesale" does not
> describe what `polymarket-signals` depends on. Its 23:43Z run fetched **207 crypto markets**, kept 29 of 500 under the
> strict filter and produced 28 probability signals, 4 picks, 10 Kalshi signals and 11 whale picks. The 410 belongs to a
> different endpoint; do not switch this workflow off on the strength of the line below. See
> `reports/push-retry-falls-through-2026-12-10T0010Z.md`.

# Upstream endpoint health - measured 2026-12-09

The `dead upstream endpoint` class in the remediation plan (21 workflows, 1,473 markers) was built from log
counts. Counts cannot tell you whether an endpoint is retired or was merely throttled during one run, so this
calls each cited endpoint directly and records the answer.

## Measured

| endpoint | status | verdict |
|---|---|---|
| `data-api.binance.vision/api/v3/ticker/price` | 200 | live |
| `data-api.binance.vision/fapi/v1/premiumIndex` | **404** | path retired - but only referenced from a *test fixture* in `test_gha_job_tracker.py`, deliberately, to prove the tracker classifies 404s. Not a defect |
| `fapi.binance.com/fapi/v1/premiumIndex` | 200 | live (the replacement, if futures premium is wanted) |
| `blockchain.info/q/hashrate` | **404** | retired - **already fixed in code**: `cross_aggregation/enhanced_data_feeds.py:116` now uses the charts API and says so in a comment |
| `blockchain.info/q/getdifficulty` | 200 | live |
| `blockchain.info/q/unconfirmedcount` | 200 | live |
| `api.blockchain.info/charts/{hash-rate,difficulty,mempool-count}` | 200 | live |
| `api.bybit.com/v5/market/tickers` | 200 | live |
| `api.bybit.com/v5/market/instruments-info` | 200 | live |
| `data-api.polymarket.com/{positions,trades,activity,value}` | **410 Gone** | **wholesale retired** - every path, not just positions |
| `gamma-api.polymarket.com/{markets,events}` | 200 | live (different shape: markets/events, not per-wallet positions) |
| `api.pullpush.io/reddit/search/{submission,comment}` | **timeout (15s)** | unreachable; `predictions/scrapers/reddit_scraper.py` already falls back to `reddit.com/r/<sub>/new/.json` |
| `data.sec.gov/submissions/CIK…json` | 200 | live |
| `community-api.coinmetrics.io/v4/timeseries` | 200 | live |

## What is actually left

Only one endpoint is dead with no substitute: **Polymarket's `data-api` host returns 410 for every route.** Three
clients still point at it - `copy_trader_intel/polymarket_trade_tracker_client.py`,
`prediction_market_agents/polymarket_whale_tracker.py`, `tools/polymarket_whale_validate.py`. Both call sites
already catch the error and log a warning, so runs degrade rather than crash; the cost is a wasted request and a
leg of the pipeline that produces nothing. Replacing it needs a wallet-positions source, and `gamma-api` does not
provide one - it serves markets and events, not per-wallet holdings. That is a product decision, not a URL swap.

Everything else in this class is either already fixed (`hashrate`), live (`bybit`, `sec`, `coinmetrics`,
`binance spot`), a test fixture (`premiumIndex`), or covered by a fallback (`pullpush` -> reddit json).

## Method

`urllib` with a desktop UA, 10-15 s timeouts, one request per URL, no retries. A 404 from a *path* and a 410 from
an entire *host* are different results and are recorded differently above - the remediation plan could not make
that distinction because it only ever saw error counts.

