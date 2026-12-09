# cross-db-audit — SILENT (corrected)

**Final classification: SILENT** (was CONDITION in prior stub internal classification — changed; corpus verdict SILENT_FAILURE confirmed)

## Corrected YAML facts (65 lines) — previously "not yet grepped"
- Cron `'7 6 * * *'` (daily 06:07 UTC; comment says 06:00) + push trigger on `tools/cross_db_consistency.py`/this file (main) + workflow_dispatch
- Concurrency workflow-ref, `cancel-in-progress: true`; **no permissions block**; timeout 30 min; checkout@v6 fetch-depth 1, setup-python@v6, `pip install pymysql` only, no cache, no coe
- Audit step (L47–55): single `python tools/cross_db_consistency.py` — exit-code behaviour is script-internal (script absent from snapshot, unverified)
- Report upload `if: always()` upload-artifact@v6, `audit_dashboard/data/cross_db_audit.json`, retention 30d (L57–63) — artifact-on-failure path exists

## Evidence
- CSV: Q4, CLEAN_IN_WINDOW, 10 runs in window, 0.0% failure, avg 1.0 min, verdict `SILENT_FAILURE`, note: `WARNING No strategy column`, `matched=0`, **`orphaned_live=1065`**; audit JSON 404 on main (artifact only).
- **Figure discrepancy flagged**: CSV note reads orphaned_live=1065; parent brief and prior stub read `orphaned_live=10`. Both recorded here; neither rechecked in logs this pass (GitHub 403 probe 10:22Z, reset 10:44Z). Treat 1065 as CSV-sourced, 10 as brief/stub-sourced, unresolved.
- YAML has no masking keys — silence lives in script exit-0-on-warning behaviour (prior claim, unverified locally).

## Draft fix (zero-row asserts, silent set)
1. Schema assert before audit: both DBs expose `strategy` column (e.g. probe `SHOW COLUMNS`/information_schema) else `::error` + exit 1 — never warn-and-pass on `No strategy column`.
2. Zero-row asserts on audit JSON: `matched > 0` while live rows > 0, and `orphaned_live == 0` (or explicit allowlist) — else fail job. Publish orphaned counts to step summary.
3. Add `permissions: contents: read`; keep always-upload.
