# Review stub — deploy-riseoftheclaw.yml

Workflow: `Deploy Rise of the Claw Dashboard`
File: `.github/workflows/deploy-riseoftheclaw.yml`
Severity per sweep: **SUSPECT** (schedule Q2, 393 runs; signatures `404:58`, `timeout:31`, `rate_limited:29`)

## Failing runs (evidence)

| run | conclusion | date (UTC) | event | head_sha |
|-----|-----------|-----------|-------|----------|
| 7590 (id 48266398048) | failure | 2026-12-09 09:00 | push | ce4e7c97 |
| 7591, 7589–7582 | success | 2026-12-09 09:18 → 05:16 | schedule | new |

Only **one** failure in the recent window (the only `push` run; all scheduled runs green). The failing run returns `jobs: {"jobs":[],"total_count":0}` and the run-logs endpoint returns HTTP 404 — the GitHub **workflow-registration-failure** signature (failed before any job existed).

## Error snippet (root cause, verified)

At `head_sha ce4e7c97` the file contains literal unresolved **git merge-conflict markers** in the YAML (verified via contents API at that SHA; `on:` block / `env:` shows `<<<<<<< HEAD` / `=======` / `>>>>>>> origin/main`). YAML unparseable → GitHub cannot register the workflow → 0-job failure. This is a branch-hygiene defect, not a workflow-logic defect.

The `404:58`/`timeout:31`/`rate_limited:29` historical signatures map to this workflow's known operational risks documented in-file: the `Wait for the pages artifact` step polls the Actions API (rate-limit 403 → coerced to 0, then 15×20s ≈ 5 min → timeout), and `Verify deployment` curl checks can 404 while the CDN propagates.

## YAML facts

- Triggers: `schedule` cron `'49,2 * * * *'` and `workflow_dispatch` (push trigger **removed** — currently no `push:` block).
- `concurrency.group: "github-pages"`, `cancel-in-progress: false`, `queue: max`.
- `timeout-minutes: 45`; `environment: github-pages`.
- `permissions`: `contents: write`, `pages: write`, `id-token: write`, `actions: write` (needed for artifact polling/deletion).
- `setup-python` 3.11; no pip cache. Uses `safe_push.sh` retry, artifact-addressability poll (up to ~5 min), `assert`-style failure on stale-push.

## Root cause

1. **FAIL window:** invalid YAML from **unresolved merge-conflict markers committed to the repo** at `ce4e7c97`. Registration failure → 0-job failed run. Shared with 5 other workflows on the same SHA.
2. **Recovered:** current `main` file is clean; every subsequent scheduled run succeeds.

## Draft fix

- Add a guard that greps workflow files for `<<<<<<<`/`=======`/`>>>>>>>` so conflict markers never land in `.github/workflows/`.
- The `actions: write` + artifact-poll logic is already the mitigation for rate-limit/timeout 404s; keep it. Review whether `queue: max` + `cancel-in-progress: false` delays runs under heavy push traffic.

Disposition: **keep/recovered** — scheduled path is healthy; the single failure was a one-off bad-merge commit.
