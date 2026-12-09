# Review stub — kalshi-snapshot.yml (CONDITION)

- **Repo / path:** `eltonaguiar/findtorontoevents_antigravity.ca` / `.github/workflows/kalshi-snapshot.yml`
- **Flagged:** CONDITION — schedule Q4 37 runs, 82 min, signature `timeout:2`
- **Reviewed:** 2026-12-09

## Run evidence (main, schedule only)
| Run # | Run ID | Created (UTC) | Event | Conclusion |
|---|---|---|---|---|
| 89 | 48245842907 | 2026-12-09 06:42 | schedule | success |
| 88 | 48198660739 | 2026-12-09 00:44 | schedule | success |
| 87 | 48130672309 | 2026-12-08 18:28 | schedule | success |
| 86 | 48060532941 | 2026-12-08 12:31 | schedule | success |
| 85 | 48003418914 | 2026-12-08 06:35 | schedule | success |

- All 84 schedule runs on `main`: **78 success / 1 failure / 5 cancelled**.
- Latest non-success: run 67 (47175552892, 2026-12-03) failure; run 62 (46883569426, 2026-12-02) cancelled; earlier cancels 45769293000, 45394371335, 45341521773, 44688769785 (Nov).
- Latest failing log tail (47175552892): `Terminate orphan process: pid (2407) (git)` ×3 — matches documented hang root cause (below). No non-success since 2026-12-03 (22-run green streak to run 89).
- Ignored phantom: run 90 (48266244745) push/failure on `fix/ml-retrain-requirements-pin` = known 0-job phantom.

## YAML facts
- `on.schedule`: `20 */6 * * *` (every 6h at :20) + `workflow_dispatch`; restored 2026-11-18 (previously unscheduled since Apr)
- Concurrency: group `kalshi-snapshot` (default `queue: single`), `cancel-in-progress: false`
- Job `snapshot`: `timeout-minutes: 25`, `ubuntu-latest`; `permissions: contents: write`
- No cache, no `continue-on-error`, no step retries except inside commit helper
- Commit step hardening (in YAML, dated): step `timeout-minutes: 12` (2026-12-02, run 46883569426 burned whole job as cancelled), then 2026-12-04 replaced bare `git commit`+unbounded `pull --rebase`+`push` with `safe_commit_push.sh` (`MAX_TOTAL_SECONDS=480`, `GIT_PULL_TIMEOUT=90`, jittered retries) after run 47175552892 hung ~11m on pull/rebase then orphaned git PIDs

## Classification: **RECOVERED**
The `timeout:2` signature is the Dec 2–3 push-hang incidents (cancelled 46883569426, failure 47175552892 with orphan git PIDs). Both documented fixes (step timeout + bounded `safe_commit_push.sh`) are in place in current YAML and no schedule run on main has failed since 2026-12-03.

## Recommended hardening
- None required. Keep step timeout + `MAX_TOTAL_SECONDS=480` bounds; do not revert to bare push.
