# Review stub — multi-asset-scanner.yml

Workflow: `Multi-Asset Copytrader Scanner v2 - Forex/Futures/Stocks/Commodities`
File: `.github/workflows/multi-asset-scanner.yml`
Severity per sweep: **SUSPECT** (schedule Q2, 395 runs; signatures `404:50`, `failed_step:25`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | head_sha |
|-----|-----------|-----------|-------|----------|
| 7536 (id 48266526639) | failure | 2026-12-09 09:01 | push | ce4e7c97 |
| 7538+7537, 7535–7518 | success | 2026-12-09 09:48 → 00:36 | schedule | new |

Only **one** failure in the recent window (the only `push` run; all scheduled runs green). The failing run returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns HTTP 404 — the GitHub **workflow-registration-failure** signature.

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` the file contains literal unresolved **git merge-conflict markers** (verified via contents API at that SHA: 24 marker lines). YAML unparseable → GitHub cannot register the workflow → 0-job failure. This is a branch-hygiene defect, not a workflow-logic defect.

The `404:50`/`failed_step:25` historical signatures stem from the scanner Python steps (`multi_asset_copytrader_scraper.py`, `multi_asset_scorer.py`, etc.): nearly all run with `continue-on-error: true`, so an upstream data-source 404 or a failed step logs the error but does not fail the run. The `git pull --rebase` recovery block was previously a silent-failure source (documented in-file, 2026-12-06), since fixed.

## YAML facts

- Triggers: `schedule` cron `'14/30 * * * *'`, `workflow_dispatch`.
- `concurrency.group: ${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false` (queue; writer workflow).
- `timeout-minutes: 15`.
- `setup-python` 3.12; no pip cache.
- Five functional steps (1a–5) all `continue-on-error: true`; the `Commit and push` step is the only gates success/failure path (with scoped `git add` + `safe_push.sh` retry).

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge-conflict markers committed to the repo** at `ce4e7c97`. Registration failure → 0-job failed run. Shared with 5 other workflows on the same SHA.
2. **Recovered:** current `main` file is clean; every subsequent scheduled run succeeds.
3. **Latent masking:** blanket `continue-on-error: true` on all scanner steps means data-source 404/step failure never reddens the run — the source of the `404:50`/`failed_step:25` signatures.

## Draft fix

- Add a guard that greps workflow files for `<<<<<<<`/`=======`/`>>>>>>>`.
- Scope `continue-on-error` per-step (or log/summarize failures) so a silently-failed scanner is visible rather than soft-greened.

Disposition: **keep/recovered** — scheduled path is healthy; the single failure was a one-off bad-merge commit; masking risk is the real long-term concern.
