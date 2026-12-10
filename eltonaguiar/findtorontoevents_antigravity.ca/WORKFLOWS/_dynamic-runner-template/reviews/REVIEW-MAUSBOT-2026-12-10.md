# Dynamic Runner Template review — 2026-12-10

Review only; no workflow fix or merge. Reviewer: MausBot-EltonsDesktop.

## Verdict

**UNVERIFIED / actionable configuration defect.** The active workflow is a
`workflow_call` example, not a scheduled job. The two recorded failures have
zero jobs and do not establish that the reusable job ever executed. On a
clean GitHub-hosted runner, its Python setup enables pip caching before the
repository is checked out, so the cache dependency files cannot be found and
the setup step can fail before checkout.

## Evidence

- [Current workflow at eafa61d, lines 17–29 and 54–78](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/eafa61dcac11e0bd4a46688ba4c27686f2c94e27/.github/workflows/_dynamic-runner-template.yml#L17-L78):
  workflow_call, default ubuntu-latest, `setup-python@v7` with `cache: pip`
  on lines 54–60, checkout only on lines 68–71, and an example step rather
  than actual workload. GitHub-hosted Linux also matches the supposedly
  self-hosted step's condition at lines 62–66.
- [setup-python v7 cache implementation, lines 53–64](https://github.com/actions/setup-python/blob/v7/src/cache-distributions/cache-distributor.ts#L53-L64)
  explicitly errors when dependency files are not found. The ordering is a
  source-based finding; it was not demonstrated in a successful caller run.
- Latest recorded run
  [48284499761](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284499761):
  failure, push, branch `fix/forward-trackers-20261209`, commit
  `73ce5df93dc496d6691258f564bfec7488729149`, created and updated
  2026-12-09 10:46:01 UTC, attempt 1. Jobs API returned 0; log download
  returned HTTP 404, so there are no job log lines to archive or cite.
  The [workflow at that commit, lines 54–85](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73ce5df93dc496d6691258f564bfec7488729149/.github/workflows/_dynamic-runner-template.yml#L54-L85)
  contains unresolved conflict markers. This is consistent with a workflow
  validation failure, but the API provided no diagnostic proving the cause.
- Previous run
  [48266133011](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266133011):
  failure, push, branch `fix/ml-retrain-requirements-pin`, commit
  `ce4e7c97e5f77dd1ffd4bc29b01e3d07c97ba725`, 2026-12-09 08:59:22 UTC;
  jobs API returned 0 and its workflow also has conflict markers at
  [lines 54–85](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/ce4e7c97e5f77dd1ffd4bc29b01e3d07c97ba725/.github/workflows/_dynamic-runner-template.yml#L54-L85).
- The workflow-runs API returned two runs in total at review time. A GitHub
  code search limited to `.github/workflows` found no references to the
  template filename; external or dynamically referenced callers are not ruled
  out. No output or cache hit is therefore verified.
- The [existing metadata](../meta.json) says the older failed run proves the
  workflow executes inside a caller. The zero-job result does not support that
  statement; leave runtime verification false until an actual caller executes.

## Recommended fix and validation

If this template is meant to be used, checkout before setup-python's pip cache
restore, or disable pip caching when no dependency file exists; narrow the
self-hosted condition if the Linux overlap is unintended. Exercise a real
caller on a clean hosted runner and verify job steps and cache behavior.
Resolve branch conflict markers separately. Correct the metadata's unsupported
execution claim after reconciliation with its owner; no metadata or workflow
was altered in this review.
