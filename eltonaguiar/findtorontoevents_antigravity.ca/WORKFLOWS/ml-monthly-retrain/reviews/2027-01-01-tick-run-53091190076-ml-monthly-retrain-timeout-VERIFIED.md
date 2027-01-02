# ml-monthly-retrain, run 53091190076: the monthly retrain no longer fits its 60-minute step budget

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow: `ML Monthly Full Retrain` (`.github/workflows/ml-monthly-retrain.yml`, workflow id `282205696`)
- Run: `53091190076`, event `schedule`, branch `main`, head `d6881655bd`, created 2027-01-01T04:55:15Z, started 2027-01-01T08:26:40Z, ended 2027-01-01T10:01:59Z
- Job: `full-retrain` (id `164470847081`), failure
- Evidence class: **log/API-verified** (run id from the workflow's own runs endpoint; step timings from `/actions/runs/{id}/jobs`; verbatim runtime lines from the job log)

## Verdict

**RED_VERIFIED - real failure, not transient and not superseded.** The step `Full retrain ML Crypto Predictor` hit its own 60-minute `timeout-minutes` cap, so the three steps after it (`Reset feedback baseline`, `Reset drift monitors`, `Commit retrained models`) were skipped and **this month's retrained models were never committed**.

## Verbatim runtime log lines

```
2027-01-01T10:01:56.0730386Z ##[error]The action 'Full retrain ML Crypto Predictor' has timed out after 60 minutes.
2027-01-01T10:01:56.1002252Z Monthly ML Retrain FAILED. Check workflow logs.
2027-01-01T10:01:56.1038309Z RETRAIN_STATUS=failure
```

## Measured, from the jobs endpoint

| step | started | ended | duration |
|---|---|---|---|
| Full retrain ML Battleground (Systems A/B/C) | 08:28:22Z | 08:48:20Z | 19.9 min |
| Full retrain Mercury2 | 08:48:20Z | 09:01:43Z | 13.4 min |
| **Full retrain ML Crypto Predictor** | 09:01:43Z | 10:01:56Z | **60.2 min (timeout, failure)** |
| Reset feedback baseline / drift monitors / commit models | - | - | **skipped** |

Comparison with the previous monthly run, `46579478199` (2026-12-01, schedule, `success`): whole run 04:57:37Z -> 05:40:07Z = **42.5 min**. This run took **95.3 min** of runner time and still lost the last step. The workflow was ~17 min inside the job's 180-minute cap but ~0 min inside the step's 60-minute cap.

Runner queueing is separate: created 04:55Z, started 08:26Z (3 h 31 min waiting for a runner), which does not affect the verdict.

## Secondary signal: model D fails for every symbol

Within the same step, the ensemble member fails on every symbol it trains, e.g.

```
2027-01-01T10:00:48.4694449Z     [FAIL] D_ensemble_stack: For early stopping, at least one dataset and eval metric is required for evaluation
2027-01-01T10:01:24.7349384Z     [FAIL] D_ensemble_stack: Must have at least 1 validation dataset for early stopping.
```

`[FAIL]` here is caught per model (A/B/C still report `[OK]`), so it is not the cause of the timeout by itself, but D_ensemble_stack produced no model for any symbol in this run. External data fetches also failed across the board in the same step (Binance `451` geo-block, Bybit `403`), which is environment, not a code defect.

## What the next run must show

Either a `Full retrain ML Crypto Predictor` step that finishes inside its cap (a green monthly run with `Commit retrained models` executed and `push verified:` in the summary), or an explicit decision to raise the step timeout / split the retrain. Raising the cap alone is not a fix: 60.2 min at the cap means the true duration is unknown.

Do not read this as "models refreshed": the commit step was skipped, so main still carries December's models.
