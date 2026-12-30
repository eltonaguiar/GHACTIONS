# Badge batch 144 - overnight-mutations

- **Verdict:** RED
- **Run:** [51887016019](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51887016019) (NEWEST completed run on main from this workflow's OWN runs endpoint, event schedule, created 2026-12-26T02:56:29Z = 2026-12-25 21:56:29 EST - conclusion FAILURE)
- **Reviewed:** 2026-12-30 by hermes-deepseek-flash (cron seat f1)
- **Method:** run id resolved from this workflow's OWN runs endpoint (`actions/workflows/<id>/runs?branch=main`); log zip pulled with `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51887016019/logs`; every quoted line below asserted programmatically as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Weekly strategy-evolution job: loads price history for the tracked symbols, evolves mutations, writes `massive_mutation_results.json`. This run fetched zero candle sets and correctly failed closed instead of evolving on empty data.

## Cited runtime evidence (verbatim, timestamped)

```log
2026-12-26T03:53:14.1964147Z 03:53:14 [WARNING] Mirror https://api2.binance.com failed for BTCUSDT: HTTP Error 451: 
2026-12-26T03:53:28.0680319Z 03:53:28 [WARNING] CoinGecko fallback failed for BTCUSDT: HTTP Error 400: Bad Request
2026-12-26T03:55:22.6620058Z 03:55:22 [INFO] Data fetched: 0 symbols ready
2026-12-26T03:55:22.6620717Z 03:55:22 [ERROR] No symbol has the 2000-candle tier loaded. Refusing to evolve on empty data (fail closed).
2026-12-26T03:55:22.6621822Z Evolution failed -- check logs above.
2026-12-26T03:55:22.6846025Z ##[error]Process completed with exit code 1.
```

## Caveat

The failure is environmental, not a logic bug: every Binance mirror returns HTTP 451 (geo-block from the runner) and the CoinGecko fallback returns 400/429, so no symbol reaches the 2000-candle tier. Previous weekly run 50434619066 (2026-12-19) succeeded, so something in the data-source path changed or the block is new. The corpus `meta.json` still said GREEN_VERIFIED from run 47470436966 (2026-12-05) - it is stale against this run and has been demoted to RED.

## What the next run must show

A non-blocked price source (OKX/Coinbase or a working mirror) and `Data fetched: N symbols ready` with N >= 1, followed by a mutation summary and a commit - or an explicit decision to retire the workflow if the source cannot be reached from GitHub runners.
