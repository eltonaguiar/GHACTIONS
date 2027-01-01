# batch 15 - mercury2-scan

- verdict: PROVISIONAL_GREEN (run 53057588622, success, 2026-12-31T23:47:12Z)
- evidence: latest/REVIEW.md quotes 3 verbatim runtime line(s) from the workflow's own newest run
- mechanism: The scan completed and its output commit 032480a4 was pushed on attempt 1, but audit_push wrote 0/6 picks to MySQL (record_raw_pick wrote no rows, SQLite rows removed) and every funding-rate fetch logged "all endpoints failed", so the audit-trail leg silently produced nothing..
