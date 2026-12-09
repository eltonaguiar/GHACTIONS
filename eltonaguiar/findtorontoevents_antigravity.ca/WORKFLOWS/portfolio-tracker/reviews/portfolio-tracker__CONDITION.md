# Review — portfolio-tracker.yml (CONDITION)

- **Flagged:** CONDITION — 191 runs, timeout:18, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 99 success / 1 failure (push-triggered artifact, 48266442170 on
  `fix/ml-retrain-requirements-pin`, 0 jobs)
- Recent schedule runs complete and succeed; the commit step uses `safe_push.sh`.

## Signature
- `timeout:18` historical / not reproduced. The workflow previously used a hand-rolled bare-push /
  pull `--rebase --autostash` retry loop that "blocks until the job timeout cancels the run" (YAML
  comment); it now calls `safe_push.sh` — that root cause is already fixed.

## YAML facts
- `on.schedule`: `7 * * * *` + workflow_dispatch
- Concurrency: group `portfolio-tracker`, `cancel-in-progress: false`
- `permissions: contents: write`; `timeout-minutes: 10`
- Steps: checkout (fetch-depth 1) → pytest (yfinance) → sync/mark/status → commit via `safe_push.sh`

## Classification: **CLEAN**
Only failure is a push-branch artifact; schedule runs green. The historical timeout root cause
(inline rebase loop) is already replaced by `safe_push.sh`.

## Recommended hardening
- `yfinance` quote fetch can be slow; current `timeout-minutes: 10` is adequate. No change required.
