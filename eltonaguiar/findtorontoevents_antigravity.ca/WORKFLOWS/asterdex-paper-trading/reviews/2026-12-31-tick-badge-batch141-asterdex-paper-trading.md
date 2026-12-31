# Badge batch 141 - asterdex-paper-trading

- **Verdict:** GREEN_VERIFIED
- **Run:** [52907321853](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52907321853) (latest completed from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T05:16:36Z, head 808fef39, attempt 1)
- **Reviewed:** 2026-12-31 00:53:56 EST by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/asterdex-paper-trading.yml/runs` via `gh run list --workflow asterdex-paper-trading.yml`; job log read from `gh api repos/eltonaguiar/findtorontoevents_antigravity.ca/actions/jobs/<job>/logs`; every quoted line asserted as a verbatim substring of the raw (ANSI-stripped) log; source-echo lines rejected.

## Mechanism

Runs the paper strategy once against Binance vision klines, rewrites the dashboard payload, commits the positions DB and dashboard data, pushes, then FTP-deploys dashboard.html and dashboard_data.json.

## Cited runtime evidence (verbatim)

```log
Found 0 signals:
Balance:     $1,001.13
Trades:      42 (31W / 11L)
[Klines] 10/10 symbols fetched via https://data-api.binance.vision
Dashboard data: 15 open, 42 closed, balance=$1,001.13
[main 5d65aeae] AsterDEX paper trade: 2026-12-31T05:18:22Z [skip ci]
Pushed successfully on attempt 1
mkdir: Access failed: 550 Can't create directory: File exists (/findtorontoevents.ca/findstocks/trading)
Upload complete
Deployed to: https://findtorontoevents.ca/findstocks/trading/
```

## Caveat (measured, not assumed)

This scan found 0 signals; the 15 open positions and the 73.8% WR / PF 1.47 stats are carried state from earlier runs, not this one. The `mkdir ... 550 File exists` lines are benign (the remote directories already exist) and the upload/deploy completed. The `daily-summary` job was skipped in this run.

## What the next run must show

A non-zero signal count or an explicit reason no signal fired, plus the daily-summary skip reason.
