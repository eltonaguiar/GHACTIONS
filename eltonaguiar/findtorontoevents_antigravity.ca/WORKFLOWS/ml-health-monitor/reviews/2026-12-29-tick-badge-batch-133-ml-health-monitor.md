# Badge batch 133 - ml-health-monitor

- **Verdict:** PROVISIONAL_GREEN
- **Run:** [52645246965](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52645246965) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read from `gh run view 52645246965 --log`; workflow file read for masked steps.

## Mechanism

The monitor ran and printed its report, but the report says 2/8 systems healthy and the run still exits 0: 6 systems are OFFLINE ("No models found", "No picks file"). Green here says the script executed, not that the estate is healthy, and nothing in the workflow can turn this into a failure.

## Cited runtime evidence (verbatim)

```
2026-12-30T00:24:11.7108284Z ⬛ ML Crypto Predictor [OFFLINE]
2026-12-30T00:24:11.7116581Z Summary: 2/8 systems healthy
```

## What the next run must show

Either a nonzero exit (or a ::warning annotation) when healthy systems fall below a threshold, or per-system reasons for each OFFLINE so the report is actionable.
