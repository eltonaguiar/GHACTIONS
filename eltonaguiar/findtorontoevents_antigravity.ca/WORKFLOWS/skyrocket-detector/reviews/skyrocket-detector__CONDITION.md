# Review — skyrocket-detector.yml (CONDITION)

- **Flagged:** CONDITION — 192 runs, timeout:47, rate_limited:17, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 95 success / 4 failure / 1 startup_failure
- Failures: 48266151546 (push on `fix/ml-retrain-requirements-pin`, 0 jobs — artifact),
  47503100040, 47498151567, 47492923663 (schedule, 2026-12-05 — checkout auth incident)
- 47899490116 = `startup_failure` (2026-12-07, runner provisioning) — transient platform side

## Signature
- `timeout:47 / rate_limited:17` historical, not reproduced. The detector bootstrap-trains a
  LightGBM model from Binance on first run (heavy); push contention produced rate-limits, mitigated
  by `safe_push.sh`.

## YAML facts
- `on.schedule`: `4 * * * *` + workflow_dispatch
- Concurrency: group `auto-commit-main-${{ github.workflow }}`, `cancel-in-progress: false`
- Job-level `permissions: contents: write`; `timeout-minutes: 25`
- Checkout `token: GH_PAT || github.token`, `fetch-depth: 0`, `filter: blob:none`
- Steps: pip (numpy/pandas/sklearn/lightgbm), conditional train, detector, commit via `safe_push.sh`

## Classification: **RECOVERED**
Recent failures are the systemic Dec-5 checkout-auth incident + a Dec-7 runner startup_failure + push
artifacts. No active timeout/rate-limit.

## Recommended hardening
- Keep `timeout-minutes: 25`; if first-run training grows, split training from scan cadence.
- The startup_failure is platform-side; no config action.
