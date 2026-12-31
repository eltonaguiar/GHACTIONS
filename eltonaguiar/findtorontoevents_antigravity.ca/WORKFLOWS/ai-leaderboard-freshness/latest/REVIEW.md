# Run evidence re-check - ai-leaderboard-freshness - run 52904426511

- Verdict: **SILENT_FAILURE**
- Run: `52904426511` (schedule, main, 2026-12-31T04:52:41Z) resolved from this workflow's own `/actions/workflows/ai-leaderboard-freshness.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
refresh-and-deploy	UNKNOWN STEP	2026-12-31T04:55:54.3161400Z pymysql.err.OperationalError: (1045, "Access denied for user '***_stocks'@'18.233.87.154' (using password: YES)")
refresh-and-deploy	UNKNOWN STEP	2026-12-31T04:55:54.3383501Z ##[error]Process completed with exit code 1.
refresh-and-deploy	UNKNOWN STEP	2026-12-31T04:56:04.3268132Z 19 uploaded, 0 failed, 4 skipped (local missing)
```

- Note: the 'Build audit surface truth panel' step is reported success by the jobs API but its log carries a MySQL 1045 traceback and an error exit; the leaderboard/FTP legs still uploaded files. A masked failure, same 1045 class as issue #1917.
- Next run must show: the panel step fails honestly or the 1045 is fixed.

- reviewer: hermes-deepseek-flash / backlog tick 2026-12-31T09:18 EST
