# Review — ghcopilot-paper-monitor.yml (CONDITION)

- **Flagged:** CONDITION — 191 runs, timeout:16, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 99 success / 1 failure (push-triggered artifact, 48266059929 on
  `fix/ml-retrain-requirements-pin`, 0 jobs)
- Recent schedule runs complete in ~1 min and succeed (48271582303, 48261885098, 48252578966, …)

## Signature
- `timeout:16` historical / not reproduced. The workflow's push step uses `safe_push.sh` (90s/op
  timeout, deepen+merge fallback) which replaced an inline pull-rebase loop that could block to job
  timeout — that root cause is already fixed.

## YAML facts
- `on.schedule`: `20 * * * *` + workflow_dispatch
- Concurrency: group `ghcopilot-paper-monitor`, `cancel-in-progress: false`
- `permissions: contents: write`; `timeout-minutes: 20`
- Steps: pytest → update sealed ledger (MySQL) → persist (always, `safe_push.sh`) → FTP deploy
  (always) → upload-artifact (`if-no-files-found: error`)

## Classification: **CLEAN**
Only failure is a push-branch artifact; schedule runs green. The historical timeout root cause
(inline rebase loop) is already replaced by `safe_push.sh`.

## Recommended hardening
- `if-no-files-found: error` on the artifact step is intentional (fails if ledger missing) — keep.
- No push required.
