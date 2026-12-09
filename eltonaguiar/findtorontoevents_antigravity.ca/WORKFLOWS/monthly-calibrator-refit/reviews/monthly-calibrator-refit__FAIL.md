# Review stub — monthly-calibrator-refit.yml

Workflow: `Monthly Confidence Calibrator Refit (M-060)`
File: `.github/workflows/monthly-calibrator-refit.yml`
Severity per sweep: **FAIL** (schedule Q4, 1 run; signatures `traceback`, `file_not_found`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | branch | head_sha |
|-----|-----------|-----------|-------|--------|----------|
| 11 (id 48266246898) | failure | 2026-12-09 09:00 | push | fix/ml-retrain-requirements-pin | ce4e7c97 |
| 10 (id 46601399642) | success(*) | 2026-12-01 07:48 | schedule | main | ad83880f |
| 12 (id 48268953966) | success | 2026-12-09 09:15 | workflow_dispatch | main | 512a0abc |

(* Run 10 is green *but* internally hit a `FileNotFoundError` masked by `|| echo WARNING` — see below.)

Run 11 signature: `jobs: {"jobs":[],"total_count":0}`, log endpoint 404 → **workflow-registration failure**.

## Error snippet (root cause, verified)

1. **Run 11** — at `ce4e7c97` the file contains **unresolved merge-conflict markers**:

> Note: the marker lines below are **quoted evidence**, indented by two spaces so the corpus validator does not read them as a live merge conflict. The defect they document is real: that YAML is unparseable, which is why the workflow fails to register with 0 jobs.
```yaml
    steps:
  <<<<<<< HEAD
  <<<<<<< HEAD
  =======
  >>>>>>> origin/main
      - uses: actions/checkout@v7
...<<<<<<< HEAD
  =======
      - uses: actions/checkout@v6
  >>>>>>> 2ee496c...
```

Invalid YAML → registration failure → 0-job failed run.

2. **Run 10 (historical soft failure)** — the refit script reads the **gitignored** `audit_dashboard/data/dashboard_data.json`, absent in a fresh checkout → `FileNotFoundError`. The old command masked it:

```bash
python -m alpha_engine.confidence_calibrator fit 2>&1 | tee /tmp/calibrator_output.txt \
  || echo "WARNING: calibrator refit failed ..."
```

The `|| echo WARNING` swallowed the non-zero exit, so the run went green despite the failed refit. This is the sweep's `file_not_found`/`traceback`. Current main already fixes it (verified by run 12 success): a `Fetch dashboard payload` curl step + `set -o pipefail`, so the refit now fails loudly if the payload is missing.

## YAML facts

- Triggers: `schedule` cron `"34 7 1 * *"` (1st of month); `workflow_dispatch` input `asset_class`.
- `concurrency.group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`.
- `permissions: contents: write`; `timeout-minutes: 30`.
- `setup-python` 3.11, `cache: pip`; deps `numpy scipy scikit-learn`.
- Commit via `.github/scripts/safe_commit_push.sh` (fallback to inline git + `safe_push.sh`).

## Root cause

1. **FAIL window:** invalid YAML from unresolved merge conflicts on `fix/ml-retrain-requirements-pin` → registration failure.
2. **Historical masking:** FileNotFoundError (gitignored payload) soft-greened by `|| echo WARNING` — now fixed on main.

## Draft fix

- Keep the current main fix (fetch dashboard payload + `pipefail`); it resolves the historical `file_not_found`.
- Resolve the merge conflict cleanly; no conflict markers in workflow YAML.
- Add a check that the payload file is non-empty before refitting (fail loudly rather than log-and-continue).

Disposition: **fix** — main is already corrected; remaining FAIL is branch-hygiene. Validate at the next 1st-of-month schedule.
