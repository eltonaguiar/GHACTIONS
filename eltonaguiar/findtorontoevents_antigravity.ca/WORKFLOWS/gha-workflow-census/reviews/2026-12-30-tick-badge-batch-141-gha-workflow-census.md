# Badge batch 141 - gha-workflow-census

- **Verdict:** GREEN_VERIFIED
- **Run:** [52647280210](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52647280210) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T00:36:50Z)
- **Reviewed:** 2026-12-30T05:55:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52647280210/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Runs the 6-hourly GHA workflow census (~420 REST calls), writes the census report and commits it to main; the census lists ACTIVE workflows whose latest run FAILED and ACTIVE workflows with no run in >14d.

## Cited runtime evidence (verbatim)

```log
conclusions: cancelled=3, failure=6, in_progress=12, never_run=25, skipped=1, success=417
error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca'
Push failed on attempt 1...
4e5412b8e..9426173ee  HEAD -> main
Pushed successfully on attempt 2
```

## Caveat

Push attempt 1 lost a race with a peer commit; attempt 2 rebased and pushed (4e5412b8e..9426173ee). The census's own failure list at this run: torontoevent.net Spike Scanner, Secret rotation check, Statistical Rigor Validation, Branch Large File Duplicate Guard, Overnight Mutations, Dynamic Runner Template.

## What the next run must show

The next 6-hourly census should push on attempt 1 or show the same retry-recovered pattern, and a shrinking ACTIVE-workflows-with-failed-latest-run list.
