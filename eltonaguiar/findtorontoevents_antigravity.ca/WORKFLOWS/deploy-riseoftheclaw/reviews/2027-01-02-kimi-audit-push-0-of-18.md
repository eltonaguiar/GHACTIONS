# deploy-riseoftheclaw - KIMI audit push records nothing, step stays green - 2027-01-02

- **Verdict:** SILENT_FAILURE (unchanged; re-confirmed with current-run evidence)
- **Run:** 53259127395 (schedule, main, conclusion success, 2027-01-02T06:17:41Z, head `6c35624281`), resolved from this workflow's OWN runs endpoint (`/actions/workflows/deploy-riseoftheclaw.yml/runs`)
- **Reviewed:** 2027-01-02 by hermes-deepseek-flash
- **Method:** run zip via `/actions/runs/53259127395/logs`; every quoted line asserted verbatim as a substring of the extracted log.

## Cited runtime evidence (verbatim)

```log
2027-01-02T06:20:45.6608526Z 2027-01-02 06:20:45,660 [WARNING] MySQL record_raw_pick wrote no rows for d463d341-fcb3-4938-a98c-b7c2c5946a16 (run 487f07b9-53be-4fee-a135-bf26812daefa); removing the SQLite row so the pick is not counted as recorded
2027-01-02T06:20:46.6593443Z 2027-01-02 06:20:46,659 [INFO] KIMI: 0/18 picks pushed to audit trail
```

The cause is named by an older run of the same workflow, 52897131351 (2026-12-31T03:53Z):

```log
2026-12-31T03:57:07.4370402Z 2026-12-31 03:57:07,436 [ERROR] MySQL write failed after 3 attempts: (1045, "Access denied for user 'ejaguiar1_stocks'@'172.202.117.226' (using password: YES)")
```

## Measurement

8 runs sampled spanning 2026-12-31T03:53Z..2027-01-02T06:17Z (53259127395, 53256714379, 53252551281, 53246690811, 53234510699, 53031215348, 52970736658, 52897131351): **8/8** logged `KIMI: 0/N picks pushed to audit trail` (N = 18-23) and **8/8 concluded success**. The 1045 text appears in the 2026-12-31 runs and is absent from the 2027-01-01/02 runs, where the MySQL `INSERT IGNORE` simply returns 0 rows - either way nothing is recorded and nothing fails.

## Mechanism

`KIMI_RISEOFTHECLAW/audit_push.py` has no failure path: `main()` returns normally after logging `KIMI: 0/N`, and the workflow's guard (`python .../audit_push.py || { echo ::error::; exit 1; }`) can only fire if the script exits non-zero. This is the silent-failure half of #1917 - the MySQL refusal is masked, so the job is green while the audit trail receives nothing.

## Fix opened

PR #2926 (`fix/kimi-audit-push-exit`, head `46b5ed14`): exit 1 when `audit_trail` cannot be imported or when picks exist but none were recorded; a partial push logs a warning. Verified locally with `tests/test_kimi_audit_push.py` - 2 failed against the pre-fix script, 2 passed against the branch.

## Next run must show

`N/N picks pushed to audit trail`, or the `Push KIMI picks to Audit Trail` step RED. A green run carrying `0/N` must not be accepted again.
