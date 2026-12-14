# badge-only T190 - `sec-edgar-fetch`

- run: [49295589777](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49295589777)
- event: schedule created `2026-12-14T13:19:20Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T13:19:34.4886410Z   Tickers processed: 0`
- supporting: `2026-12-14T13:19:34.4886858Z   Filings parsed: 0`
- supporting: `2026-12-14T13:19:34.4887168Z   Trades inserted: 0`
- supporting: `2026-12-14T13:19:43.5631744Z   Tickers: 0, Trades: 0`
- supporting: `2026-12-14T13:19:50.1000767Z   Tickers: 0, Trades: 0`
- supporting: `2026-12-14T13:19:50.2128935Z     CLF: 3 insiders bought $2,316,501`
- supporting: `2026-12-14T13:19:50.4350433Z   Quarter: Q3-2026  Multi-fund overlap stocks: 0`
- note: SILENT_FAILURE — issue #2318. 2 crons (weekday Form 4, Sunday 13F), 182 runs total. All three Form 4 batches returned ok=true with Tickers processed 0 / Filings parsed 0 / Trades inserted 0 in run 49295589777; same 0/0/0 in 48554839187 (2026-12-10), 48790561204 (2026-12-11), 49076487498 (2026-12-13). Endpoint is reachable (Insider Clusters: 1, CLF: 3 insiders bought $2,316,501; conviction_picks ok=true count 0 with designed ::warning). Sunday 13F leg in 49076487498 threw a JSONDecodeError, printed '13F:' and stayed green because the step ends with `|| echo "13F: $RESULT"`.
- run id resolved from this workflow's own `sec-edgar-fetch.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
