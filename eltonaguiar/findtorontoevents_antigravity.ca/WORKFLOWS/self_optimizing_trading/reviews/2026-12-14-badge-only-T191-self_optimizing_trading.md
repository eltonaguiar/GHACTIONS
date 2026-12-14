# badge-only T191 - `self_optimizing_trading`

- run: [49383468872](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49383468872)
- event: schedule created `2026-12-14T20:20:03Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T20:22:51.1636167Z 2026-12-14 20:22:51,163 - __main__ - INFO - 🔄 Total Trades: 0`
- supporting: `2026-12-14T20:22:49.8309410Z 2026-12-14 20:22:49,830 - __main__ - INFO - Insufficient trades (0) for risk adjustment`
- supporting: `2026-12-14T20:22:50.5826745Z 2026-12-14 20:22:50,582 - __main__ - WARNING - CoinGecko failed, marking unhealthy: 0`
- supporting: `2026-12-14T20:22:51.1633910Z 2026-12-14 20:22:51,163 - __main__ - INFO - 💰 Equity: $10,000.00`
- supporting: `2026-12-14T20:23:22.7028044Z  Equity: $10,000.00 |  Return: +0.00% |  Win Rate: 0.0% |  Risk: 2.0%`
- note: SILENT_FAILURE — issue #2321. Cron `13 */4 * * *`, 1,179 runs. `python self_optimizing_bot.py` runs with PRIMARY_EXCHANGE=FREE_DATA and blank COINGECKO_API_KEY/CRYPTOCOMPARE_API_KEY; CoinGecko fails on every symbol, all 5 symbols are skipped as WARNING, and the cycle finishes with 0 trades, equity $10,000.00, return +0.00%. Same 0-trade output in 5/5 runs checked (49383468872, 49333903648, 49286305445, 49244348704, 49212173853) plus 49086874319 from 2026-12-13. The commit message still claims 'Performance validated and auto-tweaked / Risk levels adjusted based on win rate'; the loop never raises and nothing asserts data/trade counts. Push succeeded on attempt 3.
- run id resolved from this workflow's own `self_optimizing_trading.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:11 EST
