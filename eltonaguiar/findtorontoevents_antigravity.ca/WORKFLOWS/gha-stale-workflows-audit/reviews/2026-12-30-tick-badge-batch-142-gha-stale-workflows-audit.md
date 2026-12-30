# Badge batch 142 - gha-stale-workflows-audit

- **Verdict:** GREEN_VERIFIED
- **Run:** [52685209611](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52685209611) (latest completed run from this workflow's OWN runs endpoint: conclusion success, schedule, branch main, created 2026-12-30T05:15:06Z)
- **Reviewed:** 2026-12-30T06:20:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log zip pulled with `gh api .../actions/runs/52685209611/logs`; every quoted line asserted as a verbatim substring of the raw runtime log (source-echo lines rejected).

## Mechanism

Read-only scan (job permissions `Contents: read`): lists workflows with no run in >=30 days or never run, writes the summary to the step summary, and checks the sparse-checkout/safe-push conflict guard.

## Cited runtime evidence (verbatim)

```log
Repo: eltonaguiar/findtorontoevents_antigravity.ca
Total workflows on GitHub: 464
Never run: 2
Latest run >= 30.0 days ago: 34
check_workflow_sparse_safe_push: OK (no sparse+safe_push conflicts)
```

## Caveat

By design it commits nothing (read-only) - the side effect is the produced stale inventory, so a green run with an empty list would be the suspicious case. Most stale rows are `disabled_manually`; 2 are `active` (Runner Smoke Test (Linux) 33.3d, Ops - FTP docroot locate 33.8d) and `_schedule-fields.yml` is active with no run at all.

## What the next run must show

Next scheduled run: the same inventory shape with `check_workflow_sparse_safe_push: OK`, and the active-never-run row either resolved or still named.
