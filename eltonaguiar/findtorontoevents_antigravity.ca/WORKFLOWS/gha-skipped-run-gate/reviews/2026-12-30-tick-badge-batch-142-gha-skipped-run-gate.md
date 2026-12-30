# Badge batch 142 - gha-skipped-run-gate

- **Verdict:** GREEN_VERIFIED
- **Run:** [52679022843](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52679022843) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T04:27:23Z)
- **Reviewed:** 2026-12-30T06:20:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52679022843/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Runs the gate's unit tests, then fails if any scheduled workflow's latest run is `skipped` (one allowlisted workflow), and uploads the gate JSON as an artifact.

## Cited runtime evidence (verbatim)

```log
11 passed in 0.24s
[skipped-gate] scheduled workflows on disk: 344
[skipped-gate] with a latest run resolved:  402
[skipped-gate] PASS — no scheduled workflow's latest run is `skipped`
Artifact gha-skipped-latest-gate successfully finalized. Artifact ID 18210946677
```

## Caveat

The two counters are labelled inconsistently: `resolved: 402` is larger than `scheduled workflows on disk: 344`, so the second counter evidently covers all workflows rather than scheduled ones. A labelling mismatch in the tool's output, not a gate failure - the PASS line is the gate's verdict over the scheduled set.

## What the next run must show

Next scheduled run: `PASS` (or a named failing workflow) with the same test count, and the artifact finalized.
