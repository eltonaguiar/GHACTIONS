# Badge batch 146 - crypto-ohlcv-refresh

- **Verdict:** RED
- **Run:** [52904768243](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52904768243) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion failure, created 2026-12-31T04:55:38Z (2026-12-30 23:55:38 EST), head 26780082, attempt 3)
- **Reviewed:** 2026-12-31 03:41 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/crypto-ohlcv-refresh.yml`); whole-run log archive fetched once (`GET /actions/runs/52904768243/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Hourly crypto OHLCV refresh against the fleet MySQL database.

## Cited runtime evidence (verbatim)

```log
pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'3.42.157.162' (using password: YES)")
##[error]Process completed with exit code 1.
```

## Caveat (measured, not assumed)

MySQL 1045 Access denied for the stocks user from a hosted-runner IP - the rotating-runner-IP class tracked as #1917. Nothing was fixed here.

## What the next run must show

A refresh run that connects (no 1045) and reports written rows.
