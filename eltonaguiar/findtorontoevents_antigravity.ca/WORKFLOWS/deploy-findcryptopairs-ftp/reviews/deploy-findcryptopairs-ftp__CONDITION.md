# Review — deploy-findcryptopairs-ftp.yml (CONDITION)

- **Flagged:** CONDITION — 403 runs, timeout:182, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Recent schedule runs complete in ~1 min and succeed (48274115490, 48270021821, 48265684072, …)
- Last 100 runs: 98 success / 1 failure (push-triggered artifact) / 1 cancelled
- Job 148199260700 (run 48274115490): FTP connects to both hosts, uploads 6 HTML + 5 API files,
  verify returns HTTP 200 — deploy and verify both green.
- The one `failure` (48266126184) is a **push** event on branch `fix/ml-retrain-requirements-pin`
  with **0 jobs** — a feature-branch artifact, not a schedule run.

## Signature
- The `timeout:182` flag tracks the `|| echo "timeout"` fallback in the **Verify URLs** step
  (`curl --max-time 30 ... || echo "timeout"`), i.e. a *log string*, not a job timeout. The job
  itself runs ~1 min, far under `timeout-minutes: 5`. No real active timeout signature.

## YAML facts
- Triggers: push (path-filtered) + schedule `21 */6 * * *` + workflow_run + workflow_dispatch
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`
- `permissions: contents: read`; `timeout-minutes: 5`
- FTP steps both carry `continue-on-error: true`; verify step `if: always()` + `continue-on-error`
- **HAZARD (from classified.json):** both FTP steps CO + print-only verify ⇒ job turns green even if
  nothing was uploaded (deploy masking)

## Classification: **CLEAN**
No active timeout/auth/rate-limit failure; runs are fast and green. (Flagged count is a benign
log-string artifact.) Note the deploy-masking HAZARD below.

## Recommended hardening
- Track per-host upload success and `exit 1` when **both** hosts fail (shared flag) so a total deploy
  failure cannot be masked by `continue-on-error`.
- Keep the verify `|| echo "timeout"` but consider emitting `::warning::` on non-200 so the string
  doesn't pollute classification.
