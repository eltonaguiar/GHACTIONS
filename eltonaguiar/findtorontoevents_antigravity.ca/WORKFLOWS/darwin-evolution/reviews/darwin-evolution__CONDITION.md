# Review — darwin-evolution.yml (CONDITION)

- **Flagged:** CONDITION — 192 runs, timeout:52, rate_limited:18, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 96 success / 4 failure
- Failures: 48266078397 (push on `fix/ml-retrain-requirements-pin`, 0 jobs — artifact),
  47501114372, 47496067991, 47491022365 (schedule, 2026-12-05 — checkout auth incident)

## Signature
- Historical `timeout:52 / rate_limited:18` are not reproduced in the recent window. The workflow
  already raised `timeout-minutes` 25→35 (2026-05-06 comment) because the commit step ran long; the
  heavy GP/ensemble evolution scripts run ~10–20 min. `rate_limited` likely correlates with
  main-branch push contention (mitigated via `safe_push.sh`).

## YAML facts
- `on.schedule`: `49 * * * *` + workflow_dispatch (mode/quick inputs)
- Concurrency: group `auto-commit-main-${{ github.workflow }}`, `cancel-in-progress: false`
- `permissions: contents: write`; `timeout-minutes: 35`
- Checkout `token: GH_PAT || github.token`, `fetch-depth: 0`, `filter: blob:none`
- Steps: 6 evolution scripts (each `|| echo "… failed (non-fatal)"`) + commit via `safe_push.sh`

## Classification: **RECOVERED**
Recent failures are the systemic Dec-5 checkout-auth incident + push artifacts. Timeout budget was
already raised to 35 min; no active timeout/rate-limit in the window.

## Recommended hardening
- If rate-limit/http contention recurs, stagger the heavy scripts' cadence or gate commits under
  direct contention; current `safe_push.sh` already handles push races.
- Keep `timeout-minutes: 35`; re-evaluate if GP workload grows.
