# badge-only AE — `autonomous_trading`

- run: [48909772537](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48909772537)
- event: `schedule` created `2026-12-12T00:59:57Z` (run_attempt 1, head `c2a3411619`)
- verdict: GREEN_VERIFIED_DEGRADED
- cited (runtime log line): `Final Equity: $10,000.00`
- note: Scan completed and pushed (attempt 1) but every CoinGecko history fetch failed: `CoinGecko history failed for <SYM>: You are trying to merge on datetime64[ns] and int64 columns for key 'timestamp'` and then `CoinGecko failed for <SYM>: 0, trying CryptoCompare...` for ADA/DOT/BTC/ETH/SOL. No CryptoCompare success line appears, so the fallback is unconfirmed. Outcome: Final Equity $10,000.00, Total Trades 0, Return +0.00% - a legitimately empty book, but the primary price source is broken with a pandas merge-dtype bug.
- cited line asserted present exactly once in the downloaded job log (`count == 1`)
- run id resolved from this workflow's own `/actions/workflows/autonomous_trading.yml/runs?branch=main`
- reviewer: hermes-deepseek-flash / badge-only batch AE 2026-12-12T04:00-05:00
