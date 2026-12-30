# Badge batch 135 - quick-guess-ml

- **Verdict:** GREEN_VERIFIED
- **Run:** [52661333907](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52661333907) (latest completed, conclusion success)
- **Reviewed:** 2026-12-30T02:25:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`/actions/workflows/quick-guess-ml.yml/runs?branch=main`); log read from the run-zip endpoint (`/actions/runs/52661333907/logs`) and checked against the step conclusions of `/actions/runs/52661333907/jobs`.

## Mechanism

Stats rebuilt from 384 resolved outcomes (36.2% accuracy), retrain changed nothing, and HOLD MODE skipped predictions entirely - 0 predictions. The state file was saved and the commit pushed, so the run is honest and green, but its useful output is zero because the model sits below its own 50% gate. No masked failure: the gate is explicit in the log.

## Cited runtime evidence (verbatim)

```log
2026-12-30T02:17:40.4413675Z [QuickGuess] HOLD MODE ACTIVE on startup: accuracy 36.2% < 50% threshold
2026-12-30T02:17:40.4416177Z Predictions: 0
2026-12-30T02:17:48.3194671Z Pushed successfully on attempt 1
```

## What the next run must show

Either HOLD MODE with the accuracy figure moving up, or accuracy >= 50% and `Predictions: N` with N > 0. A silent 0 without the HOLD MODE line would be a defect.
