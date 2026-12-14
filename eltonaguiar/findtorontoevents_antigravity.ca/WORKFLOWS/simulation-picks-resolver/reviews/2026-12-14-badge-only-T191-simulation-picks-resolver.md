# badge-only T191 - `simulation-picks-resolver`

- run: [49040777010](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49040777010)
- event: schedule created `2026-12-12T23:33:21Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-12T23:34:13.1531597Z Resolved 0 picks`
- supporting: `2026-12-12T23:34:11.3829453Z $SOLUSDT: No data found, symbol may be delisted`
- supporting: `2026-12-12T23:34:12.0634842Z $BTCUSDT: No data found, symbol may be delisted`
- note: SILENT_FAILURE — issue #2322. Cron `29 23 * * 6` (weekly), 33 runs. Connects to MySQL and iterates OPEN simulation_picks, but every OPEN symbol is a Binance-style pair (SOLUSDT, BTCUSDT, STRKUSDT, JTOUSDT, PYTHUSDT) that yfinance cannot quote (HTTP 404 / delisted). Per-pick `except: pass` swallows it; resolved stays 0. Same 5 symbols and `Resolved 0 picks` in 47582996177 (2026-12-05); 46202125147 (2026-11-28) resolved 16, so this regressed when the OPEN queue became all crypto perps. Still logs 'Webpage refresh triggered' and exits 0.
- run id resolved from this workflow's own `simulation-picks-resolver.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:11 EST
