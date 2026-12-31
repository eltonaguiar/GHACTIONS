# edge-stability-daily - badge re-evidencing (batch 13, 2026-12-31)

- **Verdict:** RED
- run: 52878202284 (schedule, main, failure, 2026-12-31T02:29Z)
- workflow: .github/workflows/edge-stability-daily.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T02:29:02.1146832Z pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'48.217.229.180' (using password: YES)")
2026-12-31T02:29:02.1228474Z ##[error]Process completed with exit code 1.
```

## Mechanism

The 2026-12-31 scheduled run failed in "Regenerate edge_stability per asset class (MySQL-direct)": pymysql 1045 Access denied for user ejaguiar1_stocks from runner IP 48.217.229.180, exit code 1. Same rotating-runner-IP credential family as #1917. The previous day's run (52654082222) succeeded, so it is intermittent, not fixed.

## Next run must show

next scheduled run completes the MySQL-direct regeneration without a 1045, and commits the regenerated edge-stability files.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
