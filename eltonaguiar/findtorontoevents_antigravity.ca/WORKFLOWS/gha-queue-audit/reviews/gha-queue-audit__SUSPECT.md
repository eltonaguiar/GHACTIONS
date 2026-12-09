# Review stub — gha-queue-audit.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — permissions bug already fixed in YAML; current schedules green.

## Trigger / config
- Triggers: `schedule` every 4h (cron `17 */4 * * *`), `workflow_dispatch` (max_queued_min / dry_run inputs).
- Job `audit`: `ubuntu-latest`, `timeout-minutes: 20`. Installs `requests`.
- Permissions: `contents: write`, `actions: write` — **both were previously `read`** and the YAML comment documents the resulting failure (run 47748921478, 2026-12-07): every commit burned 8 push attempts on `403`, and the queue reaper silently no-op'd. The YAML now includes a non-destructive `--verify-write-permission` probe step that hard-fails on 401/403.
- Concurrency: dedicated `"gha-queue-reaper"` group with `cancel-in-progress: true` (deliberate).

## Signal
- ~53 runs, ~12.2 min avg.

## Evidence
- Recent schedules (12/09 00:38, 04:25, 08:27) all success. No scheduled failures in current window; only the shared `fix/ml-retrain-requirements-pin` push fails (run 48266574822).

## Root cause
- Historical failure was a **permission regression**: `contents/actions: read` made the report commit fail (`403`) and made the reaper a no-op. Confidence: high — this is explicitly documented in the workflow file and matches the flagged span.

## Recovered?
- Yes. The permissions block and the verify-write probe were added. No further action.
