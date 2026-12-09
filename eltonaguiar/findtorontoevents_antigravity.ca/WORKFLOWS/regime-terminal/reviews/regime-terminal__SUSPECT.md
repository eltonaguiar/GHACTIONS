# Review stub — regime-terminal.yml

Workflow: `Regime Terminal - HMM Live Scanner`
File: `.github/workflows/regime-terminal.yml`
Severity per sweep: **SUSPECT** (schedule Q2, 389 runs; 9.38% fail; signatures `timeout:7`, `failed_step:7`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | head_sha |
|-----|-----------|-----------|-------|----------|
| 7645 (id 48266195660) | failure | 2026-12-09 08:59 | push | ce4e7c97 |
| 7647–7646, 7644–7623 | success | 2026-12-09 09:42 → 22:11 | schedule | new |

Only **one** failure in the recent window (the only `push` run; all scheduled runs green). The failing run returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns HTTP 404 — the GitHub **workflow-registration-failure** signature.

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` the file contains literal unresolved **git merge-conflict markers** (verified via contents API at that SHA: 33 marker lines). YAML unparseable → GitHub cannot register the workflow → 0-job failure. This is a branch-hygiene defect, not a workflow-logic defect.

The historical `timeout:7`/`failed_step:7` signatures map to the `Commit regime state data` step (runs under `if: always()` with its own `timeout-minutes: 5`): if the 3-attempt push to `main` fails, the step exits 1 → run goes red. The `assert_no_conflict_markers.sh` guard is already called before commit.

## YAML facts

- Triggers: `schedule` cron `'36,6 * * * *'`, `workflow_dispatch`.
- `concurrency.group: regime-terminal`, `cancel-in-progress: false` (queue).
- `timeout-minutes: 15` on the scan job; `timeout-minutes: 5` on the commit step.
- `setup-python` 3.12; no pip cache.
- Commit step gated by `if: always()` and `assert_no_conflict_markers.sh`; uses `GH_PAT || github.token` for push with 3-attempt retry.

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge-conflict markers committed to the repo** at `ce4e7c97`. Registration failure → 0-job failed run. Shared with 5 other workflows on the same SHA.
2. **Recovered:** current `main` file is clean; every subsequent scheduled run succeeds.

## Draft fix

- The file already guards against conflict markers (`assert_no_conflict_markers.sh`); extend that guard to a pre-commit/actionlint grep over all `.github/workflows/*.yml` so a bad merge never lands unparseable YAML again.
- The 5-min `timeout-minutes` on the push step is the documented source of the timeout failures; consider `cancel-in-progress` semantics under push collisions.

Disposition: **keep/recovered** — scheduled path is healthy; the single failure was a one-off bad-merge commit.
