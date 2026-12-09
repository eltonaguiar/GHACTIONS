# audit3-evidence — CONDITION (corrected)

**Final classification: CONDITION** (unchanged; prior C7 = HARDEN, retained as prior claim)

## Run signature
- Prior stub (unverified this pass): latest schedule main 47758436650 success 2026-12-07T05:43:44Z; prior 46361554717 success 2026-11-30.
- This pass: GitHub 403 rate-limit 10:22Z (reset 10:44Z) — **runs unverified**.

## Corrected YAML facts (117 lines) — prior stub confirmed, one nuance
- Cron `'41 5 * * 1'` (Mon 05:41 UTC) + workflow_dispatch; concurrency group `audit3-evidence`, `cancel-in-progress: false`; permissions `contents: write`; timeout 15 min; no cache, no coe, no artifact upload
- DB/evidence assert step IS hard-failing (no coe): `assert schema == "audit3.evidence.v1"`, `assert n_records >= 40` (L63–65) — prior stub's "does not fail on DB error" refers to script-internal DB fallback, unverified (script not in snapshot)
- Commit retry loop (L80–86): `git pull --rebase || true`, push, `sleep $((i*5))`, after 3 attempts `::error ... could not push` + `exit 1` — loop does fail loudly; weakness is only backoff/rebase-masking
- FTP deploy (L88–117): creds-absent → `::warning` + exit 0 (L94–97, registry committed but not deployed, green); `ftplib.FTP(host, timeout=120)`, `ftp.quit()` at end with **no try/finally** — leak if storbinary raises

## Evidence
- CSV: Q4, 1 run, 1.0 min, 0.0% failure, `GREEN_VERIFIED`, coe=0, timeout 15.
- Prior C7 HARDEN items verified in YAML (no artifact, tight timeout, FTP no-finally); run-level regressions unverified this pass. Weekly cadence = thin evidence base.

## Draft fix
1. Wrap FTP in `try/finally: ftp.quit()` (or contextlib.closing).
2. Add `upload-artifact@v6, if: always()` for `audit3_evidence.json`; add `cache: 'pip'` (pymysql only).
3. Route commit through `safe_push.sh` instead of hand-rolled loop (keep final `::error`+exit 1 semantics).
4. Consider timeout 15→20 min or split DB-build/deploy jobs.
