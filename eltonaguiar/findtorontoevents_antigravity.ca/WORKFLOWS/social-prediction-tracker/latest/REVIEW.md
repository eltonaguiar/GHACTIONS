# Badge batch 5 - social-prediction-tracker - 2026-12-31

- **Verdict:** SILENT_FAILURE
- **Run:** 53003762155 (newest on main; conclusion success, created 2026-12-31T16:56:13Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow social-prediction-tracker.yml --branch main`; log read with `gh run view 53003762155 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
[ERROR] audit_trail.mysql: MySQL write failed after 3 attempts: (1045, "Access denied for user 'ejaguiar1_stocks'@'3.41.210.134' (using password: YES)")
[WARNING] audit_trail.recorder: MySQL record_raw_pick wrote no rows for 156315b7-4c1f-46c2-bd3d-0bcd6b0ccb6c (run 096b98ed-9b7a-448f-8a6f-ed31cbc35ea2); removing the SQLite row
[INFO] predictions.audit_push: Audit push complete: 0 recorded, 126 skipped from 6 platforms (run_id=096b98ed-9b7a-448f-8a6f-ed31cbc35ea2)
```

## Mechanism

The run is green, but every MySQL write failed after 3 attempts (1045 from runner IP 3.41.210.134), the SQLite rows were deleted in response, and the audit push finished `0 recorded, 126 skipped` while reporting status ok. So 126 tracked predictions vanished from the audit trail with a green badge. Same defect class as #1917 / mercury2-scan, not a credential leak.

## Next run must show

A run where MySQL writes succeed (0 skipped) or the push fails the job when `recorded == 0 and skipped > 0`.
