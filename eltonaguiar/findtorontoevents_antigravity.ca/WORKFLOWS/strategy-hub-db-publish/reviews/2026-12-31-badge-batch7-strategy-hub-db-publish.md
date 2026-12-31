# Badge batch 7 - strategy-hub-db-publish - 2026-12-31

- **Verdict:** RED
- **Run:** 53008286468 (newest completed on main; conclusion failure, schedule, created 2026-12-31T17:27:01Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow strategy-hub-db-publish.yml --branch main`; log read with `gh run view 53008286468 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31T18:26:56.3684637Z pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'135.232.117.206' (using password: YES)")
2026-12-31T18:27:03.6300233Z ##[error]Process completed with exit code 1.
```

## Mechanism

Two consecutive scheduled runs failed at the MySQL publish steps: pymysql got error 1045 Access denied for user 'ejaguiar1_stocks' from two different runner IPs (135.232.117.206, 20.163.39.238), then the job exited 1. That is the rotating-runner-IP 1045 class tracked as #1917, not a leaked credential. The strategy measurement leg did produce output before the DB step (e.g. 'oos cot_extreme_fade ... OOS_FAILS'), so the failure is the publish, not the analysis. A third run (53017244557) was in flight at review time.

## Next run must show

The DB publish steps must log a successful connection (no 1045) and the job must exit 0; a 1045 from a new runner IP confirms the rotating-IP class rather than a bad password.
