# deploy-riseoftheclaw alternating red: deduped MySQL pick counted as a failed write

- Date: 2027-01-02 11:14 EST
- Workflow: `Deploy Rise of the Claw Dashboard` (`.github/workflows/deploy-riseoftheclaw.yml`, id 281978514), schedule `49,2 * * *`
- PR: eltonaguiar/findtorontoevents_antigravity.ca#2932 (branch `fix/kimi-audit-push-dedup`, head `7b5ea91b8`)

## Symptom

The workflow alternates red/green. Runs from this workflow's own runs endpoint:

| run | started | conclusion |
|---|---|---|
| 53320550602 | 2027-01-02T15:53:32Z | success |
| 53315401671 | 2027-01-02T15:09:50Z | success |
| 53313504823 | 2027-01-02T14:53:30Z | failure |
| 53308508835 | 2027-01-02T14:10:10Z | success |
| 53306625032 | 2027-01-02T13:53:20Z | failure |
| 53301897255 | 2027-01-02T13:10:05Z | failure |
| 53300121931 | 2027-01-02T12:53:42Z | failure |

Failing run 53313504823, verbatim runtime lines:

```
2027-01-02T14:56:53,170Z [WARNING] MySQL record_raw_pick wrote no rows for 5dd49dca-... (run 8a702e54-...); removing the SQLite row so the pick is not counted as recorded
... (19 identical warnings)
2027-01-02T14:56:53,822Z [INFO] KIMI: 0/19 picks pushed to audit trail
2027-01-02T14:56:53,822Z [ERROR] KIMI: no picks reached the audit trail (0/19) - failing here so the red names the DB push, not a later step
2027-01-02T14:56:53,842Z ##[error]audit_push.py failed - DB push did not complete
```

"Success" run 53308508835 shows the same warnings and passes only because one pick was new:

```
2027-01-02T14:13:40,105Z [INFO] KIMI: 1/19 picks pushed to audit trail
2027-01-02T14:13:40,105Z [WARNING] KIMI: partial push - 1/19 picks reached the audit trail
```

## Cause (measured in main's code, not inferred from the log alone)

- `audit_trail/mysql_schema.sql`: `at_raw_picks.dedup_hash CHAR(64) UNIQUE`.
- `audit_trail/mysql_client.py::mysql_record_raw_pick` writes with `INSERT IGNORE INTO at_raw_picks ...`, so a duplicate dedup_hash affects 0 rows.
- `audit_trail/recorder.py::record_raw_pick` deletes the SQLite row and returns None when MySQL affected 0 rows.
- `KIMI_RISEOFTHECLAW/audit_push.py` exits 1 when 0 picks count as recorded.

The workflow runs twice an hour and re-emits the same picks (`compute_dedup_hash(symbol, direction, entry, signal_ts)` is stable for the same signal), so the second run of an hour stores nothing new and goes red. The 0-row outcome is duplicate suppression, not a refused write: the earlier run in the same hour stored the same 19 picks.

## Fix (PR #2932)

`mysql_record_raw_pick` now checks `SELECT id FROM at_raw_picks WHERE dedup_hash = %s LIMIT 1` when the insert affects 0 rows, and returns 1 (recorded) if the pick is already in the trail. A real failure finds no row and still returns 0, so the existing red-on-real-failure contract is kept.

## Verification

- New `tests/test_mysql_raw_pick_dedup.py` (5 tests) + pinned `tests/test_recorder_mysql_dualwrite.py`, `tests/test_kimi_audit_push.py`, `tests/test_audit_trail_dedup_hash_warning.py`: **16 passed** on Python 3.14.10 locally.
- The 5 new tests **fail on the unpatched file** (`git checkout -- audit_trail/mysql_client.py` then re-run) and pass after restoring the patch, so they catch the defect.

## Not done

- No merge (the PR is for review by the repo owners).
- The workflow still re-scans and re-pushes duplicates twice an hour; this PR only stops the false red. Skipping the second push entirely would be a separate change.
