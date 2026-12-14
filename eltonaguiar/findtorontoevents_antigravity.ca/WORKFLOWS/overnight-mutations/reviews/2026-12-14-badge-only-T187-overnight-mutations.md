# badge-only T187 - `overnight-mutations`

- run: [48922187597](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48922187597)
- event: schedule created `2026-12-12T02:56:39Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-12T02:59:35.0526644Z 02:59:35 [INFO] Data fetched: 0 symbols ready`
- supporting: `2026-12-12T02:57:29.5337473Z 02:57:29 [WARNING] Mirror https://api1.binance.com failed for BTCUSDT: HTTP Error 451: `
- supporting: `2026-12-12T02:59:35.0734431Z 02:59:35 [INFO] [Gen    0/500] Best=0.0000 GenBest=0.0000 T1surv=0 T2pass=0 Evals=800 Time=126s GenTime=0.0s`
- supporting: `2026-12-12T02:59:40.2659491Z 02:59:40 [INFO] TIER 3 results: 0/200 passed`
- supporting: `2026-12-12T02:59:40.3998414Z [main 2a161e1f] Overnight mutation results 2026-12-12 [skip ci]`
- note: Weekly cron '55 2 * * 6'. Binance HTTP 451 on all 5 mirrors for all 6 symbols (90 mirror failures; CoinGecko fallback 15 failures, only 3 successes at 42 candles for the 100 tier). run_massive_mutations.py:999-1002 guards only btc_100, which the 42-candle CoinGecko response satisfies, so the run proceeds with data_2000 empty for all symbols: 500 generations x 800 genomes all Best=0.0000, TIER 3 0/200, final_survivors=0, results JSON (top_genomes []) committed. Same 'Data fetched: 0 symbols ready' on 48491829468 (12-10), 47470436966 (12-05), 46100487115 (11-28), 43544555067 (11-14), 41158560307 (10-31). Issue #2312.
- run id resolved from this workflow's own `overnight-mutations.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:54 EST
