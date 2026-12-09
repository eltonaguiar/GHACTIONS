# Review stub — ai-model-portfolios-daily.yml

Workflow: `AI-Model Portfolios — Daily EOD`
File: `.github/workflows/ai-model-portfolios-daily.yml`
Severity per sweep: **FAIL** (schedule Q4, 6 runs; signatures `404:8`, `401:6`, `traceback`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | branch | head_sha |
|-----|-----------|-----------|-------|--------|----------|
| 148 (id 48266034056) | failure | 2026-12-09 08:58 | push | fix/ml-retrain-requirements-pin | ce4e7c97 |
| 147–139 | success | Nov 26 – Dec 8 | schedule | main | — |

Failure signature: run 148 returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns 404 → **workflow-registration failure** (no job ever created).

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` the file contains literal **unresolved merge-conflict markers**:

> Note: the marker lines below are **quoted evidence**, indented by two spaces so the corpus validator does not read them as a live merge conflict. The defect they document is real: that YAML is unparseable, which is why the workflow fails to register with 0 jobs.
```yaml
      - name: Checkout
  <<<<<<< HEAD
  <<<<<<< HEAD
        uses: actions/checkout@v7
  =======
        uses: actions/checkout@v6
  >>>>>>> 2ee496c...
```

Invalid YAML → workflow cannot be registered → run fails with 0 jobs. All main schedule runs (139–147) are green; only the conflicted-branch push run fails.

Soft-failure evidence on **green** main run 145 (2026-12-04): per-symbol data-source errors are logged as warnings and do not fail the engine:

```
##[warning] _stooq_history failed for AGBA: 404 Client Error: Not Found ... s=agba.us
##[warning] _cryptocompare_history failed for MATICUSDT: 401 Client Error: Unauthorized ... min-api.cryptocompare.com
##[warning] _coingecko_history failed for UNIUSDT: 429 Client Error: Too Many Requests
```

This explains the sweep's `404:8`/`401:6`.

## YAML facts

- Triggers: `schedule` cron `"56 22 * * 1-5"`; `workflow_dispatch` boolean input `dry_run`.
- `concurrency.group: ai-model-portfolios-daily`, `cancel-in-progress: false` (serializes daily runs).
- `permissions: contents: write`.
- `timeout-minutes: 30`.
- `setup-python` 3.11; deps `pip install pymysql yfinance requests`.
- Engine step (`run_daily.py --apply`) deliberately has **no** `continue-on-error` (honesty fix, #1389).
- `export_json` and FTP steps use `continue-on-error: true` but are paired with honest `Surface ... failure` steps that exit 1 on failure.
- Commit via `.github/scripts/safe_push.sh`.

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge conflicts** on `fix/ml-retrain-requirements-pin` → registration failure, 0-job failed run.
2. **Data-noise:** 404/401/429 from upstream price sources (stooq, cryptocompare, coingecko) are soft warnings — expected for delisted/unsupported symbols but noisy and potentially hiding real coverage gaps.

## Draft fix

- Resolve the merge conflict cleanly; add a conflict-marker guard on workflow files.
- Keep the existing honesty gates (they are good). Optionally aggregate per-symbol 404/401 into a summary and alert on *rate* rather than per-line warnings.
- Ensure `ALPHAVANTAGE_API_KEY`/DB secrets are set so the 401s are not secret-related.

Disposition: **fix/keep** — main schedule is green; FAIL is branch-hygiene; consider deprecating the noisiest symbol sources.
