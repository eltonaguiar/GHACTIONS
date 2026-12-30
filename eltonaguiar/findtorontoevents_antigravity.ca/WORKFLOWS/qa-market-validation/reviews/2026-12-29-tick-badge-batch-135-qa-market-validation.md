# Badge batch 135 - qa-market-validation

- **Verdict:** SILENT_FAILURE
- **Run:** [52652095666](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52652095666) (latest completed, conclusion success)
- **Reviewed:** 2026-12-30T02:25:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`/actions/workflows/qa-market-validation.yml/runs?branch=main`); log read from the run-zip endpoint (`/actions/runs/52652095666/logs`) and checked against the step conclusions of `/actions/runs/52652095666/jobs`.

## Mechanism

The run concluded success and every step (including 'Commit the QA artifact') is success, but the push leg failed: the first push was rejected (fetch first), then blobless fetch / rebase pull / merge pull each hit their caps, the 600s budget was spent, and the step's `|| echo` converted the terminal `##[error]` into a warning. The QA artifact was produced and NOT published; it stayed on the ephemeral runner and is lost. Green badge, no side effect.

## Cited runtime evidence (verbatim)

```log
2026-12-30T01:28:33.5474055Z ##[error]Commit/push budget 600s exhausted before backoff; aborting
2026-12-30T01:28:33.5476990Z ##[warning]qa_market_validation.json push failed - the artifact stays local until the next successful push
```

## What the next run must show

A real push-success line (or the commit step failing red) - not a warning saying the artifact stays local. Until then the QA artifact on main is stale.
