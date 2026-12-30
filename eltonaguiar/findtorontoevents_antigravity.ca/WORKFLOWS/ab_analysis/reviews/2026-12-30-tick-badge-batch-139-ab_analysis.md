# Badge batch 139 - ab_analysis

- **Verdict:** GREEN_VERIFIED
- **Run:** [52456744213](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52456744213) (latest completed from this workflow's OWN runs endpoint, conclusion success, schedule, branch main, created 2026-12-29T05:28:58Z)
- **Reviewed:** 2026-12-30T04:40:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/ab_analysis.yml/runs`; log read with `gh run view --log`; every quoted line asserted as a verbatim substring of the raw log (source-echo lines rejected).

## Mechanism

Runs the A/B analysis pipeline (7 steps: PF verification, correlation-regime sidecar, commodity carry-momo, CFTC COT fetch, Tier-2 winner verify, CT=F DSR gate, zero-PnL detector) and publishes a job summary. All 7 steps report success.

## Cited runtime evidence (verbatim)

```log
all 7 steps succeeded
| CT=F DSR gate | success |
per master-plan: CT=F NOT LIVE_ELIGIBLE if DSR < 0.85
```

## Caveat

The CT=F DSR gate itself returns verdict FAIL (observed 0.0 vs threshold 0.85) and is surfaced only as a ::warning in the job summary. That is a legitimate research outcome (no edge), not a silent failure - the step succeeded and the failure is printed. The gate is advisory, so the green run badge is honest for execution but must not be read as "strategy passed".

## What the next run must show

If the DSR gate is meant to block promotion, it needs to fail the step; today it only warns.
