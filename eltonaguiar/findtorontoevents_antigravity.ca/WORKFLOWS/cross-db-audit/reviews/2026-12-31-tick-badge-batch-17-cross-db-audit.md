# cross-db-audit - badge re-evidencing (batch 17, 2026-12-31)

- **Verdict:** RED
- run: 52915080477 (schedule, main, failure, 2026-12-31T06:20:51Z)
- workflow: .github/workflows/cross-db-audit.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T06:56:05.0941221Z pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'128.203.197.221' (using password: YES)")
```

## Mechanism

The audit never produced a report: tools/cross_db_consistency.py:169 _connect("stocks") raised a pymysql 1045 access-denied before any comparison ran. This is the #1917 MySQL-1045 family (credential / rotating runner IP), a silent-failure class already open as an issue.

## Next run must show

next run must connect without 1045 and print the audit report; a repeat with a different runner IP confirms the #1917 rotating-IP mechanism.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
