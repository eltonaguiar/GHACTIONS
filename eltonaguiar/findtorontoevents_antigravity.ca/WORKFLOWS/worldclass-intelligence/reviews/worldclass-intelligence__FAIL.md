# Review stub — worldclass-intelligence.yml

Workflow: `World-Class Intelligence — Daily Pipeline`
File: `.github/workflows/worldclass-intelligence.yml`
Severity per sweep: **FAIL** (schedule Q4, 8 runs; signatures `401:12`, `traceback`, `module_not_found:2`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | branch | head_sha |
|-----|-----------|-----------|-------|--------|----------|
| 177 (id 48266300912) | failure | 2026-12-09 09:00 | push | fix/ml-retrain-requirements-pin | ce4e7c97 |
| 175 (id 48102287384) | failure | 2026-12-08 16:08 | push | fix/gha-scheduled-failures-20261208 | 6751e9a7 |
| 174 (id 48100756607) | failure | 2026-12-08 16:01 | push | fix/gha-scheduled-failures-20261208 | d34ab821 |
| 176 (id 48168606221) | success | 2026-12-08 21:44 | workflow_dispatch | fix/gha-scheduled-failures-20261208 | 7d0c9e3 |
| 173–168 | success | Dec 2–8 | schedule | main | — |

Key fact: every **FAIL** run returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns HTTP 404. That is the GitHub **workflow-registration-failure** signature: the workflow failed *before any job was created*, so no step log exists.

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` (run 177) the file contains literal unresolved **git merge-conflict markers** embedded in the YAML:

> Note: the marker lines below are **quoted evidence**, indented by two spaces so the corpus validator does not read them as a live merge conflict. The defect they document is real: that YAML is unparseable, which is why the workflow fails to register with 0 jobs.
```yaml
  <<<<<<< HEAD
  =======
permissions:
  contents: read
  >>>>>>> origin/main
...
    uses: actions/checkout@v7   # conflicts with @v6 side
  <<<<<<< HEAD
  =======
    uses: actions/checkout@v6
  >>>>>>> 2ee496c...
```

This makes the YAML unparseable → GitHub cannot register the workflow → the run fails with 0 jobs. Runs 174/175 (Dec 8 WIP branch) show the identical 0-job failure.

Soft-failure evidence on **green** main runs (run 170, 2026-12-04 log): a real traceback is emitted but hidden because nearly every Python step has `continue-on-error: true`:

```
Traceback (most recent call last):
ModuleNotFoundError: No module named 'mysql'
```

Scripts also hit the PHP API endpoints; when `key=livetrader2026` (hardcoded) is rejected the curl steps log 401s — captured in the sweep's `401:12`.

## YAML facts

- Triggers: `schedule` cron `'30 11 * * 1-5'` and `'55 14 * * 0'`; `workflow_dispatch` (input `module`).
- `concurrency.group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`.
- `timeout-minutes: 30`.
- `setup-python` 3.11, `cache: pip`, `cache-dependency-path: scripts/worldclass/requirements.txt`.
- Almost every functional step sets `continue-on-error: true` (steps 3–12).
- Uses reusable workflow `.github/workflows/_schedule-fields.yml` (clean at both failing SHAs — not the cause).

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge conflicts committed to branch(es)** (`fix/ml-retrain-requirements-pin`, `fix/gha-scheduled-failures-20261208`). Registration failure → 0-job failed runs. This is a branch-hygiene defect, not a workflow-logic defect.
2. **Latent masking:** blanket `continue-on-error: true` hides `ModuleNotFoundError` and 401 API failures, so production runs are green while silently degrading.

## Draft fix

- Resolve the merge conflicts cleanly; never commit `<<<<<<<`/`>>>>>>>` markers. Add a guard (actionlint/pre-commit) that greps workflow files for conflict markers.
- Remove blanket `continue-on-error` (or scope it per-step) so `ModuleNotFoundError`/401s fail loudly instead of being soft-greened.
- Replace hardcoded `key=livetrader2026` with a secret (e.g. `secrets.SM_ADMIN_KEY`).

Disposition: **fix/keep** — production path is healthy; the FAIL window is branch-hygiene; the masking issue is the real long-term risk.
