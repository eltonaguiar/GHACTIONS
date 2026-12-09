# Review — quick-guess-ml.yml (CONDITION)

- **Flagged:** CONDITION — 191 runs, timeout:34, 401:2, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 96 success / 4 failure
- Failures: 48265881276 (push on `fix/ml-retrain-requirements-pin`, 0 jobs — artifact),
  47503455526, 47498490702, 47493263179 (schedule, 2026-12-05 — checkout auth incident)

## Signature
- `timeout:34` is historical. The YAML documents repeated real timeouts that were mitigated by
  raising `timeout-minutes` 15→22→30 (comments: "bumped 8→15", "15→22", "22→30"). Recent runs
  complete under the 30-min budget. The 401:2 count is minor/historical.

## YAML facts
- `on.schedule`: `13 * * * *` + workflow_dispatch
- Concurrency: group `quick-guess-ml`, `cancel-in-progress: false`
- `permissions: contents: write`; `timeout-minutes: 30`
- Checkout `token: GH_PAT || github.token`, `fetch-depth: 1`
- Run: train + resolve_outcomes + predict_all (15 symbols × 6 horizons, ~14 min) then commit via
  `safe_push.sh` (15 attempts, exponential backoff, 180s git timeout)

## Classification: **RECOVERED**
The genuine timeout history was addressed by raising the budget to 30 min; recent failures are the
systemic Dec-5 checkout-auth incident + push artifacts.

## Recommended hardening
- Keep `timeout-minutes: 30`; re-evaluate as ML workload grows (the prior bumps followed workload
  growth).
- Watch main-branch push contention (target of `safe_push.sh`).
