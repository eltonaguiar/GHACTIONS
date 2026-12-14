# badge-only T185 - `momentum-scanner`

- run: [49338539657](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49338539657)
- event: schedule created `2026-12-14T16:43:50Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T16:44:40.9916295Z Fetched 0/21 symbols`
- supporting: `2026-12-14T16:44:40.9911887Z   [--] BTCUSDT: no data`
- supporting: `2026-12-14T16:44:40.9916527Z   [quiet] cross_agg_battleground_hybrid: no signals`
- supporting: `2026-12-14T16:44:40.9917747Z   TOTAL: 0 picks from 5 strategies`
- supporting: `2026-12-14T16:44:40.9920690Z **No picks generated** ? market conditions don't meet any strategy's entry criteria. This is expected and means filters are working correctly.`
- supporting: `2026-12-14T16:44:41.6107060Z WARNING: api_failover import failed (module 'importlib' has no attribute 'util'), falling back to Binance-only`
- supporting: `2026-12-14T16:44:41.6108364Z WARNING: Binance price fetch from https://api.binance.com failed: HTTP Error 451: `
- note: WARNING/FINDING: 29 of the last 30 runs of momentum-scanner.yml print 'Fetched 0/21 symbols' and 'TOTAL: 0 picks from 5 strategies' (48401176606 2026-12-09T20:44Z .. 49338539657); only 49290332015 (2026-12-14T12:51:13Z) fetched 21/21 and got 8 picks. Same log shows the cause: check_top_picks_outcome.py:21 `import importlib, types` then :24 importlib.util -> AttributeError -> 'falling back to Binance-only', then Binance HTTP 451; generate_tracked_picks.py:48 uses api.binance.com only and :74 `except Exception: return None`. The workflow still prints 'This is expected and means filters are working correctly.' Issue #2306.
- run id resolved from this workflow's own `momentum-scanner.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 12:09 EST
