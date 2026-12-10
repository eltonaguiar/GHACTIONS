# DB Credentials Test: review, 2026-12-10

**Verdict:** Historical success verified; current connectivity unverified. The
workflow is manually disabled, despite the tracker's ACTIVE_WORK classification.
This is a review only; no workflow fix or test run was made.

## Evidence

- GitHub Actions workflow `283086391`, `.github/workflows/db-credentials-test.yml`,
  reports `disabled_manually`; the current file has only a manual
  `workflow_dispatch` trigger.
- Latest run [45763680381](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45763680381),
  attempt 1, started 2026-11-26 05:45:38 UTC, concluded success at
  05:48:13 UTC, commit `4f2583958a1a916473dc1479b561e80e25c356ac`.
  Job `139719381684` started 05:46:36 and completed 05:48:12 UTC.
- The `gh run view --log` concatenated output, lines 279-290, lists ten
  database results `OK` and `10/10 databases authenticated`. This establishes
  successful authentication at that time and on that runner, not now or from
  other runners. The `deals` database reports zero tables (line 281); whether
  that is expected is not established by this connectivity test.
- At the run's commit, `tools/test_db_credentials.py` lines 55-60 count missing
  credentials as failures; lines 64-75 connect and query table counts; lines
  76-94 count exceptions and return nonzero on any failure. Thus the observed
  success is supported by output, not merely a green badge.
- Job step timestamps show checkout took approximately 85 seconds
  (05:46:37-05:48:02), versus about one second for the test. The current
  checkout uses `filter: blob:none`; inspect checkout/network timing before
  changing caching or optimizing this infrequently dispatched workflow.

## Follow-up

Correct the tracker classification to reflect the manually disabled state.
If current connectivity is needed, an authorized owner should decide whether
to enable and dispatch the workflow; do not infer current credentials or
network access from the November run. If database content is in scope, verify
independently whether zero `deals` tables is expected. Do not copy raw logs
containing runner network details or secrets into the public evidence.
