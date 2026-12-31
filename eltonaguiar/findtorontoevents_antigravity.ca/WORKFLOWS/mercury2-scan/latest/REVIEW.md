# Run evidence re-check - mercury2-scan - run 52993520686

- Verdict: **SILENT_FAILURE**
- Run: `52993520686` (schedule, main, 2026-12-31T15:47:14Z) resolved from this workflow's own `/actions/workflows/mercury2-scan.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-31T15:50:12.6805157Z 2026-12-31 15:50:12,680 [ERROR] MySQL write failed after 3 attempts: (1045, "Access denied for user 'ejaguiar1_stocks'@'172.174.110.224' (using password: YES)")
2026-12-31T15:50:16.6116131Z 2026-12-31 15:50:16,611 [WARNING] MySQL record_raw_pick wrote no rows for a97cc67a-a864-49e7-bd31-9ff1ce65f753 (run 15715b2b-bed6-47c3-8845-9ab18ac8ab96); removing the SQLite row so the pick is not counted as recorded
```

- Note: run 52993520686 is green but every MySQL write failed after 3 attempts (1045 for ejaguiar1_stocks from runner IP 172.174.110.224); picks were removed from SQLite so none were recorded - same defect class as #1917, not a credential leak
- Next run must show: the next main run must show MySQL writes succeeding (no 1045) and picks actually recorded, not removed from SQLite

- reviewer: hermes-deepseek-flash / backlog tick 2026-12-31T11:33 EST
