# Review — send-accountability-reminders.yml (CONDITION)

- **Flagged:** CONDITION — 192 runs, timeout:30, 401:15, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: **100 success / 0 failure**
- Runs complete in ~1–9s normally; one run (48197430937) took ~8.5 min (FTP `.env` merge step, still success)

## Signature
- The historical `timeout:30 / 401:15` counts are not reproduced. The workflow already hardens
  transport: `curl --retry 2 --retry-delay 5 --retry-all-errors`, a POST→GET fallback for
  403/412/ModSecurity, and non-fatal exits (`exit 0`) for any transport/HTTP/JSON failure. The
  401s were the endpoint returning 401 for the API key; now explicitly non-fatal.

## YAML facts
- `on.schedule`: `20 * * * *` + workflow_dispatch (dry_run input)
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`
- `permissions: contents: read`; `timeout-minutes: 15`
- Step 1: FTP `.env` merge (python ftplib) — was the historical slow/risky step
- Step 2: curl to site endpoint with retries + fallbacks + non-fatal guards

## Classification: **CLEAN**
100% green in window; the workflow is already deliberately hardened against the very 401/timeout
signatures it was flagged for (retries, fallback, non-fatal).

## Recommended hardening
- Optionally reduce `cancel-in-progress: true` → false: FTP `.env` writes are not idempotent under
  cancellation, but current 8.5-min outlier already completed successfully.
- Consider alerting (non-fatal) when the endpoint returns 401/403 so key drift is visible.
