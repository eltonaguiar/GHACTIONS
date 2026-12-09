# Review stub — index-creator-content.yml (CONDITION)

- **Repo / path:** `eltonaguiar/findtorontoevents_antigravity.ca` / `.github/workflows/index-creator-content.yml`
- **Flagged:** CONDITION — schedule Q4 9 runs, 49 min, signature `timeout:2`
- **Reviewed:** 2026-12-09

## Run evidence (main, schedule only)
| Run # | Run ID | Created (UTC) | Event | Conclusion |
|---|---|---|---|---|
| 202 | 48224265013 | 2026-12-09 03:53 | schedule | success |
| 201 | 47981945455 | 2026-12-08 03:50 | schedule | success |
| 200 | 47745171539 | 2026-12-07 03:51 | schedule | success |
| 199 | 47605262007 | 2026-12-06 03:50 | schedule | success |
| 198 | 47475488287 | 2026-12-05 03:51 | schedule | success |
| 197 | 47262209721 | 2026-12-04 03:50 | schedule | **failure** |

- Last 100 schedule runs on `main`: **99 success / 1 failure** — sole failure is run 197 above.
- Latest failing log (47262209721): `Index All Creator Content (Batch 4 - remaining creators) … ##[error]Process completed with exit code 56.` (curl CURLE_RECV_ERROR) — matches YAML comment: "Former batch 4 used limit=30; run 47262209721 died at ~120s with curl 56 (proxy/host recv cut)."
- Fix landed same day (2026-12-04 footer); runs 198–202 (Dec 5–9) all success.
- Ignored phantom: run 203 (48266184377) push/failure on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## YAML facts
- `on.schedule`: `47 3 * * *` (daily 03:47 UTC) + `workflow_dispatch`
- Concurrency: workflow/ref, `cancel-in-progress: true` (the only one of this batch so configured; acceptable for daily idempotent indexing, note for consistency)
- Job `index-content`: `timeout-minutes: 30` (raised from 15m — comment: retries + ~120s proxy cliff need headroom), runner `${{ vars.ACTIONS_RUNNER_LABEL || 'ubuntu-latest' }}`
- No `permissions:` block, no checkout/setup-python — pure curl against production `fc/api/index_all_creators.php`; no cache/`continue-on-error`
- Hardening in place: curl retry helper (3 attempts, `--connect-timeout 30 --max-time 300`, exp. backoff 15s→30s), batches capped `limit<=15` (batch 4 split 45–59), HTTP 200 + 0-byte body treated as failure (issue #1389), non-200 now fails step (was silent-green `exit "${RC:-1}"` bug), final Check Results step fails if any batch lacks `"ok":true`

## Classification: **RECOVERED**
The `timeout:2` signature traces to the Dec 4 curl-56 batch-4 failure (47262209721). Documented mitigations (retry helper, batch split, 30-min timeout, fail-loud empty/non-200 handling) are in current YAML and the 5 schedule runs since are green (99/100 overall).

## Recommended hardening
- None required. Optional: flip `cancel-in-progress: true → false` for fleet consistency unless supersede-on-new-trigger is intended for this daily job.
