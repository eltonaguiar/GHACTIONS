# daily-prices-yf-refresh — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 48746955642 (schedule, attempt 1, created 2026-12-11T08:40:33Z, Daily Prices YF Refresh)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T05:10Z

## Cited log lines

```
2026-12-11T08:42:53.1067017Z refresh_daily_prices_yf | 153 tickers | window=30d | dry_run=False
2026-12-11T08:42:53.1067781Z Done | ok=153 fail=0 | new rows inserted=153 | daily_prices now 2026-12-10 / 153 tickers
```

## What this establishes

The refresh really fetched: 153 of 153 tickers returned data (`ok=153 fail=0`), 153 rows were written to `daily_prices`, and the table's newest date after the write is 2026-12-10 with all 153 tickers present.

## Caveat

The reference date written (2026-12-10) trails the run date (2026-12-11 08:40Z) by one session. That is consistent with a settled-data window and is not, by itself, evidence of a stale table — but the workflow's own guard (`all 3 attempts failed — daily_prices STALE`) only fires on a hard failure, not on a silently empty fetch, so the 153/153 count is what carries this verdict. The newest scheduled run available at review time is 2026-12-11; the badge is green as of that date only.

## Method

Run id resolved from this workflow's own `/actions/workflows/daily-prices-yf-refresh.yml/runs?branch=main&per_page=10` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`/`printf` source, `print(` source, YAML bodies) were excluded before framing — where a fact could not be established from a log line it is labelled as external evidence and sourced.
