# Review — torontoevent-rapid-validation.yml (CONDITION)

- **Flagged:** CONDITION — 194 runs, timeout:51, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Recent hourly schedule runs complete in ~40s–1 min and succeed (48266320391, 48256825503,
  48248515895, …)
- Last 100 runs: 99 success / 1 failure (push-triggered artifact)
- The one `failure` (48265901939) is a **push** event on branch `fix/ml-retrain-requirements-pin`
  with **0 jobs** — feature-branch artifact, not a schedule run.

## Signature
- The `timeout:51` flag is historical; the longest external call is `curl -m 120 --connect-timeout 30`
  to the site's validation endpoint, which is wrapped in `continue-on-error: true`. No active timeout
  shows in the recent window.

## YAML facts
- `on.schedule`: `57 * * * *` + workflow_dispatch
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`
- `permissions: contents: read`; `timeout-minutes: 30`
- Steps: checkout → write `db_config.php` (inline secrets) → FTP deploy (continue-on-error) → trigger
  validation (continue-on-error, `curl -m 120`) → status check → summary (`if: always()`)
- External `curl` uses `--connect-timeout 30` and `-m 120`; no retry/backoff on the endpoint

## Classification: **CLEAN**
No active timeout/auth failure; recent runs green. The externally-triggered validation is non-fatal by
design.

## Recommended hardening
- Add `--retry 2 --retry-delay 5 --retry-all-errors` to the validation/status curls to reduce
  transient endpoint timeouts (currently single-shot).
- Consider emitting `::warning::` if the validation response `ok:false` so silent misses are visible.
