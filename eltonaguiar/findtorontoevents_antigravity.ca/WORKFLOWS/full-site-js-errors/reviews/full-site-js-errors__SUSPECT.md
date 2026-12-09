# Review stub — full-site-js-errors.yml

**Status:** SUSPECT — reviewed. **Verdict:** Zero schedule runs exist yet; corpus "schedule 12 runs" misbuckets the lifetime total. No schedule failure to confirm.

## YAML facts
- Triggers: `schedule` `23 6 * * 1` (Mon 06:23 UTC weekly), `pull_request`/`push` (main) on spec/config/workflow paths, `workflow_dispatch`.
- Job `playwright`: pinned `ubuntu-24.04`, `timeout-minutes: 30`, Node 22, Playwright 1.58.2. Permissions: `contents: read`.
- Concurrency: `full-site-js-errors-${{ github.ref }}`, `cancel-in-progress: true`. Cache: none. `continue-on-error`: 0.

## Evidence
- Lifetime totals (verified 2026-12-09): `total_count = 12`, events only `pull_request,push,workflow_dispatch`; `event=schedule` `total_count = 0`. Workflow was created 2026-12-08, so the Monday cron has not fired yet (first expected Mon 2026-12-14).
- Latest non-phantom failure: PR run 48072816936 (2026-12-08T13:41:02Z), job 147499876606 `playwright` failure. Quoted:
  - `FAIL | VR Movies | HTTP 200 | 92439ms | 1 error(s)`
  - `Test timeout of 60000ms exceeded.`
  - `##[error]Process completed with exit code 1.`
  - The `404 Page (/404.html)` tests themselves PASS in the same log; corpus `404:4` is not this failure.
- Subsequent runs succeed, incl. 48077130662 (`workflow_dispatch`) and 48179939846 (push on `main`, 2026-12-08T22:46:28Z).
- Ignored: push failure 48266444937 (2026-12-09T09:01:11Z) on `fix/ml-retrain-requirements-pin` — known 0-job conflict-marker phantom.

## Root cause / recovered
- One live-site Playwright per-test 60s timeout on `/vr/movies.html`; later dispatch/push runs pass. No schedule evidence exists either way yet.

## Disposition
- SUSPECT remains only because schedule is unproven. No code action; judge after the first Monday schedule run.
