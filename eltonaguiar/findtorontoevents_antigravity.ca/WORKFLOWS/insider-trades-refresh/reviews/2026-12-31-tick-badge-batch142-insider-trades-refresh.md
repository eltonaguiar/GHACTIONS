# Badge batch 142 - insider-trades-refresh

- **Verdict:** GREEN_VERIFIED
- **Run:** [52291799091](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52291799091) (latest from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-28T12:08:57Z (2026-12-28 07:08 EST), head eb119b62, attempt 1)
- **Reviewed:** 2026-12-31 01:26 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/299861100/runs?branch=main`, workflow file `.github/workflows/insider-trades-refresh.yml`); whole-run log archive fetched once via `GET /actions/runs/52291799091/logs` (1 REST call), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Weekly SEC Form 4 pull across 153 tickers and upsert of insider transactions into MySQL (max 12 filings per ticker, 30-day lookback).

## Cited runtime evidence (verbatim)

```log
##[warning]SM_ADMIN_KEY is not set - admin endpoints will reject this run
2026-12-28 12:09:51 [refresh_insider_trades] INFO: refresh_insider_trades | dry_run=False | 153 tickers | lookback=30d max_filings=12
2026-12-28 12:09:51 [insider_tracker] INFO: Loaded 10317 ticker-to-CIK mappings
2026-12-28 12:14:57 [refresh_insider_trades] INFO: Done | tickers ok=119 fail=34 | rows upserted=1457 | open-market BUYS (P)=19
```

## Caveat (measured, not assumed)

Two measured caveats: `SM_ADMIN_KEY` is unset so admin endpoints reject (announced, not fatal), and 34 of 153 tickers failed - the log shows them as ETF/index symbols with `no CIK` (e.g. QQQ, TLT, SPY-family ETFs), i.e. data-coverage gaps, not crashes. 1457 rows were still upserted.

## What the next run must show

Either the no-CIK failures drop (mapping fixed) or the workflow states that ETFs are expected to fail; SM_ADMIN_KEY set if admin writes are actually needed.
