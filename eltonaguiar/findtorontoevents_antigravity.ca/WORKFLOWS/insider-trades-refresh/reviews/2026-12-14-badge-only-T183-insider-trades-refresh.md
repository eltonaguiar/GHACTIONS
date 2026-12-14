# badge-only T183 - `insider-trades-refresh`

- run: [49283322008](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49283322008)
- event: schedule created `2026-12-14T12:12:04Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T12:18:34.8863576Z 2026-12-14 12:18:34 [refresh_insider_trades] INFO: Done | tickers ok=119 fail=34 | rows upserted=1691 | open-market BUYS (P)=26`
- supporting: `2026-12-14T12:12:42.2998457Z 2026-12-14 12:12:42 [insider_tracker] INFO: Loaded 10338 ticker-to-CIK mappings`
- supporting: `2026-12-14T12:12:41.8625860Z ##[warning]SM_ADMIN_KEY is not set - admin endpoints will reject this run`
- note: 119/153 tickers fetched, 1691 rows upserted, 26 open-market buys. The 34 fails are all ETFs/index ETFs (QQQ, VOO, VTI, TLT, ...) logged as 'no CIK' — expected, ETFs have no SEC insider filings. SM_ADMIN_KEY unset warning is generic boilerplate; the run upserts via DB_* secrets, not admin endpoints.
- run id resolved from this workflow's own `insider-trades-refresh.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 10:55 EST
