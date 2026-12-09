# Review stub — quan-engine-live.yml

Workflow: `QUAN ENGINE - Live Autonomous Scanner`
File: `.github/workflows/quan-engine-live.yml`
Severity per sweep: **SUSPECT** (schedule Q2, 384 runs; 8% fail; signature `failed_step:5`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | head_sha |
|-----|-----------|-----------|-------|----------|
| 7469 (id 48265913262) | failure | 2026-12-09 08:57 | push | ce4e7c97 |
| 7471–7470, 7468–7448 | success | 2026-12-09 09:48 → 22:46 | schedule | new |

Only **one** failure in the recent window (the only `push` run; all scheduled runs green). The failing run returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns HTTP 404 — the GitHub **workflow-registration-failure** signature.

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` the file contains literal unresolved **git merge-conflict markers** (verified via contents API at that SHA: 54 marker lines). YAML unparseable → GitHub cannot register the workflow → 0-job failure. This is a branch-hygiene defect, not a workflow-logic defect.

The `failed_step:5` historical signature maps to the `Verify audit trail persisted to MySQL` step (`python -m quan_engine.audit_push --verify-last-run --require-mysql`): it intentionally turns a red job when the cycle's picks exist nowhere durable (issue #1564 item E). The `Commit results` step also runs `assert_no_conflict_markers.sh` before commit.

## YAML facts

- Triggers: `schedule` cron `'43,13 * * * *'`, `workflow_dispatch` (with `mode` input).
- `concurrency.group: quan-engine-live`, `cancel-in-progress: false` (queue).
- `timeout-minutes: 25`.
- `setup-python` 3.11 with `cache: pip`; `checkout` uses `sparse-checkout` (scoped paths).
- `Push picks to audit trail` and `Resolve TP/SL outcomes` run `continue-on-error: true`; the MySQL verify step and `Commit results` are the hard gates.

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge-conflict markers committed to the repo** at `ce4e7c97`. Registration failure → 0-job failed run. Shared with 5 other workflows on the same SHA.
2. **Recovered:** current `main` file is clean; every subsequent scheduled run succeeds.

## Draft fix

- Add a pre-commit/actionlint guard that greps all `.github/workflows/*.yml` for `<<<<<<<`/`=======`/`>>>>>>>`.
- Keep the MySQL verify gate as-is (it is the intended hard failure); the `continue-on-error` steps mask scanner/audit-push failures, which is the source of some `failed_step` noise.

Disposition: **keep/recovered** — scheduled path is healthy; the single failure was a one-off bad-merge commit.
