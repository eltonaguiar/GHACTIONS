# Badge batch 135 - prediction-quality-tracker

- **Verdict:** GREEN_VERIFIED
- **Run:** [52649114322](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52649114322) (latest completed, conclusion success)
- **Reviewed:** 2026-12-30T02:25:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`/actions/workflows/prediction-quality-tracker.yml/runs?branch=main`); log read from the run-zip endpoint (`/actions/runs/52649114322/logs`) and checked against the step conclusions of `/actions/runs/52649114322/jobs`.

## Mechanism

Tracker ran over Active: 85 / Closed: 541 / 720 history entries, fetched BTC at $48,120.51, wrote the snapshot (720/720 history entries) and pushed its commit. The snapshot itself is alarming: directional accuracy 27.11%, profit factor 7d/all 0.2063/0.424, Sharpe -9.0195, max drawdown 834.11% - that is a strategy-quality finding for the operator, not a workflow failure. `[SKIP] strong_signals.json not present` is a handled skip, not an error.

## Cited runtime evidence (verbatim)

```log
2026-12-30T00:50:19.7781324Z 2026-12-30 00:50:19 [PredictionQuality] INFO Saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/prediction_quality_history.json
2026-12-30T00:50:28.3915978Z Pushed successfully on attempt 1
```

## What the next run must show

The same `Saved to .../prediction_quality_history.json` line plus a successful push, and directional accuracy must not fall further; either a strong_signals.json producer appears or the SKIP is documented as intended.
