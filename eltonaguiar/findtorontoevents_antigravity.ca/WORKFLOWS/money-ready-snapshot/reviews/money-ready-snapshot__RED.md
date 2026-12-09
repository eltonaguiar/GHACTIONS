# Review stub — money-ready-snapshot.yml

**Status:** RED (corpus) — reviewed. **Verdict:** Workflow itself is recovered/healthy; RED is the data verdict (`MONEY_READY: none`), not a workflow gate failure.

## YAML facts
- Triggers: `schedule` `52 6 * * *` daily (header comment "06:15 UTC" is stale vs cron 06:52), `workflow_dispatch`.
- Job `snapshot`: `timeout-minutes: 10`, Python 3.12. Permissions: `contents: write`.
- Concurrency: `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`. Cache: none. `continue-on-error`: 0.

## Evidence
- Schedule scan `per_page=100`: exactly 1 non-success — 48006222230 `cancelled` (2026-12-08T06:55:17Z, `main`). Neighbours green: 48248370872 (2026-12-09T07:00:51Z), 47768566669, 47620284481, 47491423556, 47285114488, 47055377431, 46829922385, 46595756539, 46370777285.
- Cancelled run job 147272972845 — snapshot generated, push raced, then timeout/cancel. Quoted:
  - `! [rejected] main -> main (fetch first)`
  - `error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca'`
  - `##[error]The operation was canceled.` (2026-12-08T07:06:00Z, ~10-min timeout)
- Latest green run 48248370872, job 148112377904: success; masked-failure check clean — `##[error]` 0, `::warning` 0, `::error` 0. Quoted content verdict:
  - `# wrote audit_dashboard/data/money_ready_verdict.json`
  - `# archived money_ready_2026-12-09.json (203 archives retained)`
  - `# MONEY_READY: none`
- Ignored: push failure 48266395697 (2026-12-09T09:00:54Z) on `fix/ml-retrain-requirements-pin` — known 0-job conflict-marker phantom.

## Root cause / recovered
- Two distinct things conflated in the corpus RED label: (1) data verdict — no asset class is money-ready, which this reporter workflow correctly publishes while green; (2) one transient Dec 8 cancel from a non-fast-forward push race inside the 10-min timeout, recovered Dec 9.

## Disposition
- Keep RED as the data verdict; workflow SUSPECT → recovered. No workflow action — do not read `MONEY_READY: none` as a job failure.
