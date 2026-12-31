# Badge batch 142 - ml-model-autotraining

- **Verdict:** GREEN_VERIFIED
- **Run:** [52873249919](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52873249919) (latest from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-31T00:46:48Z (2026-12-30 19:46 EST), head fdb7f92d, attempt 1)
- **Reviewed:** 2026-12-31 01:26 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/282050195/runs?branch=main`, workflow file `.github/workflows/ml-model-autotraining.yml`); whole-run log archive fetched once via `GET /actions/runs/52873249919/logs` (1 REST call), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Checks resolved-signal volume (last 6h window plus the DB backlog) and only trains when there is enough data or a forced retrain; uploads a SHAP report when it trains.

## Cited runtime evidence (verbatim)

```log
Total resolved signals: 0
New signals (last 6h): 0
Insufficient data: 0/50 signals
Needs training: False
Reasons: []
Training not needed. Skipping.
```

## Caveat (measured, not assumed)

Honest no-op, but note the state it reveals: model directories are absent (`No existing models` / `No quality models` / `No risk models`) and the initial-model branch requires >= 50 resolved signals, so with 0 it skips. The SHAP artifact step also had nothing to upload (`No files were found with the provided path`). The green badge proves the gate executed, not that any model exists right now.

## What the next run must show

Either a nonzero resolved-signal count that trips training, or an explicit statement that the resolved-signal source (forward-tracking DB/artifact) is empty - because 0 forever means the producer feeding this workflow is dead, not that training is unnecessary.
