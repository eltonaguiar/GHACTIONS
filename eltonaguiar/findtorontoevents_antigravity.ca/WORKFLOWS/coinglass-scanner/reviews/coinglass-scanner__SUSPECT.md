# Review stub — coinglass-scanner.yml

Workflow: `Coinglass DNA Scanner`
File: `.github/workflows/coinglass-scanner.yml`
Severity per sweep: **SUSPECT** (schedule Q2, 197 runs; signatures `401:33`, `404:14`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | head_sha |
|-----|-----------|-----------|-------|----------|
| 4289 (id 48266197462) | failure | 2026-12-09 08:59 | push | ce4e7c97 |
| 4290, 4288–4266 | success | 2026-12-09 09:39 → 10:35 | schedule | new |

Only **one** failure in the recent window (the only `push` run; all scheduled runs green). The failing run returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns HTTP 404 — the GitHub **workflow-registration-failure** signature.

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` the file contains literal unresolved **git merge-conflict markers** (verified via contents API at that SHA: 21 marker lines). YAML unparseable → GitHub cannot register the workflow → 0-job failure. This is a branch-hygiene defect, not a workflow-logic defect.

The `401:33`/`404:14` historical signatures map to the Coinglass API interaction inside `python -m coinglass_strategies`: API key/permission 401s and data-endpoint 404s are logged but do not fail the run (scanner steps are not red on upstream API errors), and the periodic `--summary` Discord notify can 404 if the webhook/payload is stale.

## YAML facts

- Triggers: `schedule` cron `'32 * * * *'` (hourly), `workflow_dispatch` (with `mode` input).
- `concurrency.group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false` (queue; writer workflow).
- `timeout-minutes: 15`.
- `setup-python` 3.11; no pip cache.
- `Push picks to audit trail` runs `continue-on-error: true`; `Commit data changes` uses `GH_PAT || github.token` + `safe_push.sh` (5-attempt backoff).

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge-conflict markers committed to the repo** at `ce4e7c97`. Registration failure → 0-job failed run. Shared with 5 other workflows on the same SHA.
2. **Recovered:** current `main` file is clean; every subsequent scheduled run succeeds.
3. **Latent masking:** `continue-on-error` + non-failing API steps mean external 401/404s are soft-greened (the source of those signatures).

## Draft fix

- Add a guard grepping `.github/workflows/*.yml` for `<<<<<<<`/`=======`/`>>>>>>>`.
- Surface Coinglass API 401/404s (e.g. a warning summary step) so upstream auth failures are visible instead of silent.

Disposition: **keep/recovered** — scheduled path is healthy; the single failure was a one-off bad-merge commit.
