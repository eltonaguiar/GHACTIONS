# Review stub — torontoevent-deploy-riseoftheclaw.yml

Workflow: `[torontoevent.net] Deploy Rise of the Claw`
File: `.github/workflows/torontoevent-deploy-riseoftheclaw.yml`
Severity per sweep: **SUSPECT** (schedule Q2, 641 runs; signatures `timeout:69`, `404:50`, `failed_step:5`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | head_sha |
|-----|-----------|-----------|-------|----------|
| 8385 (id 48265952329) | failure | 2026-12-09 08:58 | push | ce4e7c97 |
| 8386, 8384–8377 | success | 2026-12-09 09:29 → 05:28 | schedule | new |

Only **one** failure in the recent window (and it is the only `push` run; all scheduled runs green). The failing run returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns HTTP 404 — the GitHub **workflow-registration-failure** signature (failed before any job existed, so no step log).

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` the file contains literal unresolved **git merge-conflict markers** in the YAML (verified via contents API at that SHA; the `on:` block shows `<<<<<<< HEAD` / `=======` / `>>>>>>> origin/main`). The YAML is unparseable → GitHub cannot register the workflow → the push-triggered run fails with 0 jobs. This is a branch-hygiene defect, not a workflow-logic defect.

The `404:50`/`timeout:69` historical signatures come from the step's FTP + curl health-check runs (non-fatal; the `Verify deployment` step is `continue-on-error: true`, and FTP/curl timeouts log 404/`000` without failing the run).

## YAML facts

- Triggers: `schedule` cron `'17/30 * * * *'`, `workflow_dispatch`, and `push` (main, path-filtered to `KIMI_RISEOFTHECLAW/**`, `tools/**`, `alpha_engine/live_dashboard.html`, `.github/workflows/torontoevent-deploy-riseoftheclaw.yml`, etc.).
- `concurrency.group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`.
- `timeout-minutes: 30`.
- `setup-python` 3.11; no pip cache.
- FTP deploy steps (`torontoevent.net`, `findtorontoevents.ca`/50webs) both `continue-on-error: true`; `Verify deployment` also `continue-on-error: true`.

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge-conflict markers committed to the repo** at `ce4e7c97`. Registration failure → 0-job failed run. Shared with 5 other workflows on the same SHA.
2. **Recovered:** current `main` file is clean; every subsequent scheduled run succeeds.

## Draft fix

- Add a pre-commit/actionlint guard that greps workflow files for `<<<<<<<`/`=======`/`>>>>>>>` so conflict markers never land in `.github/workflows/` again.
- Optional: `cancel-in-progress: true` + a path-filtered push trigger still cancels long FTP deploys on CI-heavy push traffic; consider queue or removing the push trigger (the 30-min cron already guarantees freshness).

Disposition: **keep/recovered** — scheduled path is healthy; the single failure was a one-off bad-merge commit.
