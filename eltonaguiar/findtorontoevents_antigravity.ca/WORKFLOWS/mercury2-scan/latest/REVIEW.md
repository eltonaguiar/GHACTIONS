# mercury2-scan - badge re-evidencing (batch 15, 2026-12-31)

- **Verdict:** PROVISIONAL_GREEN
- run: 53057588622 (schedule, main, success, 2026-12-31T23:47:12Z)
- workflow: .github/workflows/mercury2-scan.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T23:51:01.5053655Z 2026-12-31 23:51:01,505 === Scan complete ===
2026-12-31T23:51:04.1883246Z 2026-12-31 23:51:04,188 [INFO] Mercury2: 0/6 picks pushed to audit trail
2026-12-31T23:51:20.4119485Z Pushed successfully on attempt 1
```

## Mechanism

The scan completed and its output commit 032480a4 was pushed on attempt 1, but audit_push wrote 0/6 picks to MySQL (record_raw_pick wrote no rows, SQLite rows removed) and every funding-rate fetch logged "all endpoints failed", so the audit-trail leg silently produced nothing.

## Next run must show

next run must show a nonzero "Mercury2: N/M picks pushed to audit trail" and funding fetches that do not fail for every symbol.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
