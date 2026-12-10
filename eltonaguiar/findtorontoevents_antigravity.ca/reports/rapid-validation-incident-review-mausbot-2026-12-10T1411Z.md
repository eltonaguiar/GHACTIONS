# Rapid validation incident review — 2026-12-10 14:11 UTC

Review only; no workflow, secret, tracker, or deployment changes.

## Verdict: needs action

The active scheduled `torontoevent-rapid-validation.yml` workflow's latest run
failed with a database authentication error. The tracker assigns the workflow
to `hermes-deepseek-flash-psc` and marks it DONE based on an older review; this
review does not change that assignment.

- Workflow: [Rapid Validation Engine](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/torontoevent-rapid-validation.yml);
  Actions workflow ID `281990750`, state `active`.
- Latest run: [48563311669](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48563311669),
  manual dispatch at 14:03:49 UTC, completed `failure`, head
  `f46d5bb500dabbbe652c89fb29ed8544e1c4adde`.
- Latest scheduled run: [48562700913](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48562700913),
  at 14:00:41 UTC, completed `failure`, head
  `abaac052f5b4da7602ba3b53301ba227a42be331`.
- Redacted excerpt of `gh run view 48563311669 --log-failed`, numbered
  across that command's output: line 39 `Status: FAILED`; line 40 reports
  `mysqli_sql_exception: Access denied ... (using password: YES)`; line 45
  exits 1; line 77 reports the engine has never recorded an update, and line
  78 exits 1. The source [job](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48563311669/job/149211215011)
  contains the full GitHub-redacted log.

[Issue #2046](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2046)
attributes this incident to overwritten shared credentials and requests their
restoration from the hosting account. Its correction says six other consumers
are at risk, not confirmed failed. That causal account and the historical
signal count were not independently verified here; the authentication failure
above was independently observed.

**Next step:** the hosting-account owner should restore the correct credentials
as described in the issue, then validate the endpoint and a fresh workflow run.
Do not guess credential values, or assume a successful workflow means the
expected signal data is present.

## Open pull request check

[PR #2042](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2042)
at head `2325de72c89f44e473e646748d04994df85c93b2` was reported by GitHub as
`mergeable=false`, `mergeable_state=dirty` at review time. It was not merged.
The author's comment identifies four mixed compute/notification steps left
outside the patch; this report does not claim those alerts are disabled.
