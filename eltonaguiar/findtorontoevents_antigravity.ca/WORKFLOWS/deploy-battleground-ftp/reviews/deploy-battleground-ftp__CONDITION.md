# Review — deploy-battleground-ftp.yml (CONDITION)

- **Flagged:** CONDITION — 228 runs, timeout:144, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Recent schedule runs complete in ~1 min and succeed (48268091104, 48265683896, 48258671654, …)
- Last 100 runs: 99 success / 1 failure (push-triggered artifact)
- The one `failure` (48266019132) is a **push** event on branch `fix/ml-retrain-requirements-pin`
  with **0 jobs** — feature-branch artifact, not a schedule run.

## Signature
- The `timeout:144` flag tracks the `curl --max-time 30 ... || echo "timeout"` fallback in the
  **Verify URLs** step — a benign log string, not a job timeout. Job runs ~1 min, far under
  `timeout-minutes: 5`. No active timeout signature.

## YAML facts
- Triggers: push (path-filtered) + schedule `59 * * * *` + workflow_run + workflow_dispatch
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`
- `permissions: contents: read`; `timeout-minutes: 5`
- FTP steps both `continue-on-error: true`; verify `if: always()` + `continue-on-error`
- **HAZARD (classified.json):** both FTP steps CO + print-only verify ⇒ job green even if nothing uploaded
- Failure notify step (`if: failure()` → Discord sandbox webhook)

## Classification: **CLEAN**
No active timeout/auth/rate-limit failure; runs are fast and green. (Flagged count = benign log-string
artifact.) Note the deploy-masking HAZARD.

## Recommended hardening
- Track per-host upload success and `exit 1` if **both** hosts fail, so total deploy failures can't be
  masked by `continue-on-error`.
- Emit `::warning::` on non-200 verify instead of printing bare `timeout`.
