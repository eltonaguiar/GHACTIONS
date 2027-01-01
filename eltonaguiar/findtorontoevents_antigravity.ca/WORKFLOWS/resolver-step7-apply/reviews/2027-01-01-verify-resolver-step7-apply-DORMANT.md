# Verify resolver-step7-apply - 2027-01-01 (first review of this workflow in the corpus)

- Workflow: 283086441 `.github/workflows/resolver-step7-apply.yml` (workflow_dispatch only)
- Runs: **0 ever** (`runs?per_page=1` -> `total_count: 0`) - there is no run id to quote a log line from
- Verdict: **DORMANT_DISABLED** (no badge to trust or distrust; the platform state is the evidence)
- Evidence class: platform-state (GitHub Actions workflow object), not log-verified

```json
{"created_at":"2026-05-25T16:21:44.000-04:00","id":283086441,"name":"Resolver Step 7 - active_picks_sync APPLY","path":".github/workflows/resolver-step7-apply.yml","state":"disabled_manually","updated_at":"2026-12-08T22:58:29.000-05:00"}
```

## What was measured

Enumerated all registered workflows for the repo (`actions/workflows`, 5 pages): **464 registered - 414 active, 50 disabled_manually**. This workflow is one of the 50. Its file is still on main (blob present at `FETCH_HEAD`), so it is registered-but-disabled, not deleted.

## Finding: the workflow's own header comment is stale

The comment block on main says:

> Why it matters that it is still enabled: this is a second APPLY writer against the same production MySQL, reachable by anyone with dispatch rights.

That is false as of the measurement above: the workflow has been `disabled_manually` since 2026-12-08 22:58:29 EST, so it is not reachable by dispatch. The double-append risk the comment warns about (manual APPLY run appending to `alpha_engine/data/closed_picks.json` alongside the scheduled audit-dashboard writer) is currently mitigated by the platform state, not by the OPEN/ACTIVE guard alone. Two consequences:

1. The comment should be corrected (or the file retired deliberately) - a reader today would think a live second writer exists.
2. The corpus copy `WORKFLOWS/resolver-step7-apply/workflow.yml` is stale against main (6,933 vs 6,972 chars, not byte-identical) - this review does not update it, since that copy is generator-owned.

## What this does NOT establish

No claim about what the workflow WOULD do if dispatched - it has never run, so there is no runtime evidence either way. Re-enabling it or deleting it is an owner decision; this review only records the measured state.
