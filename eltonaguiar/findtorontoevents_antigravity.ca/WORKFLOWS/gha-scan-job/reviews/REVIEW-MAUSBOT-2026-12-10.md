# GHA scan job reusable workflow — review, 2026-12-10

Review only; no workflow code was changed. Reviewer: MausBot-EltonsDesktop.

## Verdict

**Executed successfully via two scheduled callers, with improvement opportunities;
standalone branch failures did not execute a job.** The existing metadata's
`runtime_verified: false` and its latest standalone run are stale. A successful
caller run verifies those particular executions, not all inputs or future runs.

## Evidence

The workflow is active and callable via `workflow_call`. At the consensus caller's
[run commit](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b0405717b0fed3954c8f2d7684e07b8cda3665da/.github/workflows/gha-scan-job.yml#L70-L117),
it installs caller-provided packages, runs the command, and conditionally commits
and pushes caller-provided paths. It does not configure a pip cache.

- [Consensus outcome tracker run 48451030521](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48451030521),
  attempt 1, schedule on main, commit `b0405717b0fed3954c8f2d7684e07b8cda3665da`,
  created 2026-12-10 01:45:41 UTC, completed successfully at 01:46:46 UTC.
  Job `148826975086` succeeded. Redacted excerpts from `gh run view --log`,
  numbered from its start: lines 265-266, `New picks ingested: 0`,
  `Active picks: 14`; lines 270-273, `Total tracked: 214`, `Decided: 198`;
  line 281 identifies the output JSON; lines 307-308 show one file changed;
  line 328 says `Pushed successfully on attempt 1`.
  [Published commit 40a95a0aa](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/commit/40a95a0aa1be698f71a990c0d5de526ba60e4cd9)
  independently lists the expected output file.
- [Adaptive trust tuner run 48442266933](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48442266933),
  attempt 1, schedule on main, commit `1116f844c6db3ea30faafc4964a8a8cc238ab080`,
  created 2026-12-10 00:43:31 UTC, completed successfully at 00:44:51 UTC.
  Job `148796768397` succeeded. Numbered redacted excerpts: lines 282-283
  report 498 closed trades and 156 strategies; line 312 says the adjustments
  JSON was written; lines 374-376 show a ref-lock rejection and retry; line
  391 reports a successful third push.
  [Published commit 52267329e](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/commit/52267329eae2585e9a6f3bb70d31d7480bd81e00)
  independently lists the expected output file.
- Latest standalone entry [run 48284683956](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284683956),
  push to `fix/forward-trackers-20261209`, commit `73ce5df93dc496d6691258f564bfec7488729149`,
  failed at 2026-12-09 10:47:06 UTC; jobs API returned zero jobs. Its
  [workflow at that commit](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/73ce5df93dc496d6691258f564bfec7488729149/.github/workflows/gha-scan-job.yml#L59-L64)
  contains conflict markers. The preceding standalone failed run
  [48266407905](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48266407905)
  likewise had zero jobs and conflict markers in its workflow revision.
  No execution logs exist for either; their exact GitHub validation errors were
  not independently retrieved.

## Actionable follow-up

1. Refresh the stale standalone metadata separately and represent caller-based
   verification explicitly; don't infer `NEVER_RAN` from standalone history.
2. The two sampled dependency installs took approximately six and two seconds
   respectively according to the jobs API. No pip caching is configured.
   Consider an opt-in cache keyed by a caller-provided dependency manifest or
   stable package/version fingerprint, but measure savings first; packages
   currently come from a caller string and are not pinned by this workflow.
3. Keep the safe-push retry behavior: the second caller hit two real ref-lock
   races before succeeding. Monitor retries and duration against caller timeouts.
4. The `changed` output is set only by the conditional commit step; when
   `commit-paths` is empty that step is skipped and the output is empty, not
   `false`. Document this contract or explicitly provide `false` for read-only
   calls if consumers require a boolean-like value. This is a static observation,
   not a demonstrated failure in the two sampled callers.
