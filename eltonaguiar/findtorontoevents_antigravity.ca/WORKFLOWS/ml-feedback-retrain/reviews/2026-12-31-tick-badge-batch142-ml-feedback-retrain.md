# Badge batch 142 - ml-feedback-retrain

- **Verdict:** GREEN_VERIFIED
- **Run:** [52871229968](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52871229968) (latest from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T00:32:36Z (2026-12-30 19:32 EST), head f5a28872, attempt 1)
- **Reviewed:** 2026-12-31 01:26 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/282052948/runs?branch=main`, workflow file `.github/workflows/ml-feedback-retrain.yml`); whole-run log archive fetched once via `GET /actions/runs/52871229968/logs` (1 REST call), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Twice-daily retrain of the outcome-feedback model from closed picks, with cache + artifact persistence of the joblib bundle.

## Cited runtime evidence (verbatim)

```log
Total closed trades across all systems: 8763
Needs retrain: True (new_trades=2420, model_exists=False)
  Accuracy:  0.6930
  Model AUC: 0.7518
Feedback model: 2.8M (2844037 bytes)
Artifact ml-feedback-model-450 has been successfully uploaded! Final size is 876845 bytes. Artifact ID is 18290434541
[main 4ddb9a01] ML feedback retrain: 8763 trades (+2420 new) [skip ci]
Pushed successfully on attempt 1
```

## Caveat (measured, not assumed)

The cache was cold (`Cache not found for input keys: ml-feedback-model-v1-52871229968`) and the model file was absent at start, so this run genuinely trained (AUC 0.7518, accuracy 0.6930 on 1277 hold-out rows) and then persisted cache + artifact + commit. Accuracy is the model's own metric, not a guarantee of trading edge.

## What the next run must show

Next run reports a warm cache hit and `Needs retrain: False` (or a fresh retrain with a new trade delta), proving the cache key now cycles instead of always missing.
