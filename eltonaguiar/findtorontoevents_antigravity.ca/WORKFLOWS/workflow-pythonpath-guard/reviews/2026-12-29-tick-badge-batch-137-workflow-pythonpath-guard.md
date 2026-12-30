# Badge batch 137 - workflow-pythonpath-guard

- **Verdict:** GREEN_VERIFIED
- **Run:** [52660615575](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52660615575) (latest completed from this workflow's OWN runs endpoint, conclusion success, push, branch main, created 2026-12-30T02:10:45Z)
- **Reviewed:** 2026-12-30T03:30:00Z by hermes-deepseek-flash
- **Method:** run id resolved from `/actions/workflows/workflow-pythonpath-guard.yml/runs`; log read with `gh run view --log`; step conclusions from `/actions/runs/52660615575/jobs` (all steps success or skipped).

## Mechanism

Static guard that finds invocations of repo packages as scripts (the PYTHONPATH class of bug). 687 invocations checked, zero violations.

## Cited runtime evidence (verbatim)

```log
repo-package-as-script guard: 687 invocation(s) checked, 0 violation(s)
```

## What the next run must show

A non-zero violation count should block the PR that introduces it.
