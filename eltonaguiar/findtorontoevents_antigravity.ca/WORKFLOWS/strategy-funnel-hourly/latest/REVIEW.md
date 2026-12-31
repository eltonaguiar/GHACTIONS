# Badge batch 5 - strategy-funnel-hourly - 2026-12-31

- **Verdict:** RED
- **Run:** 53009078503 (newest on main; conclusion failure, created 2026-12-31T17:32:25Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow strategy-funnel-hourly.yml --branch main`; log read with `gh run view 53009078503 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
Rebuilding strategy_funnel_data.json from ejaguiar1_stocks...
pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'4.155.196.109' (using password: YES)")
##[error]Process completed with exit code 1.
```

## Mechanism

The newest four hourly runs on main all failed at the DB rebuild step: MySQL 1045 for the runner IP, python exits 1, so strategy_funnel_data.json is never rebuilt. Same rotating-runner-IP class as #1917 (not a credential leak). The row's green badge came from an older run.

## Next run must show

A run whose DB step authenticates (no 1045) and prints a rebuilt funnel file, ending exit 0.
