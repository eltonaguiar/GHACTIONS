# Badge batch 146 - clean-ledger-v2-rebuild

- **Verdict:** RED
- **Run:** [52914131285](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52914131285) (latest completed run from this workflow's OWN runs endpoint, schedule, branch main, conclusion failure, created 2026-12-31T06:13:15Z (2026-12-31 01:13:15 EST), head a8983b9, attempt 3)
- **Reviewed:** 2026-12-31 03:41 EST by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's own runs endpoint (`/actions/workflows/<id>/runs`, file `.github/workflows/clean-ledger-v2-rebuild.yml`); whole-run log archive fetched once (`GET /actions/runs/52914131285/logs`), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Rebuilds the clean ledger v2 from the fleet MySQL database.

## Cited runtime evidence (verbatim)

```log
pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'48.216.234.235' (using password: YES)")
##[error]Process completed with exit code 1.
```

## Caveat (measured, not assumed)

MySQL 1045 Access denied from a hosted-runner IP (#1917). The step's own wrapper printed an ::error annotation naming the cause, so this one is not silent. Not fixed here.

## What the next run must show

A rebuild that connects to MySQL and reports its row counts.
