# Cross-aggregator PR #2026 review

Review only; no workflow fix or merge. Checked 2026-12-10 around 13:49 UTC.
PR head: `60270a3cd5c0670754f14dc6baa94442ac939c5d`.

## Verdict: needs changes

The proposed audit-push annotation only runs if `audit_push.py` exits nonzero
([workflow](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/60270a3cd5c0670754f14dc6baa94442ac939c5d/.github/workflows/cross-aggregator.yml#L208-L214)).
But missing audit imports return a skipped result, and unsuccessful writes are
counted as skipped before returning `ok`; `main` logs the result without
returning a failing status
([audit_push.py](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/60270a3cd5c0670754f14dc6baa94442ac939c5d/signal_aggregator/audit_push.py#L89-L156)).
The new warning can therefore miss writer failures.

The scanner likewise catches API errors or non-200 responses and returns an
empty list ([scanner](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/60270a3cd5c0670754f14dc6baa94442ac939c5d/smart_money/scanner.py#L22-L37));
its main routine writes the resulting picks file and exits normally
([main](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/60270a3cd5c0670754f14dc6baa94442ac939c5d/smart_money/scanner.py#L143-L169)).
An upstream failure can therefore evade the new warning too.

## Run evidence

The PR's cited successful scheduled
[run 48548549132, job 149159060188](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48548549132/job/149159060188)
at `b58b8c941b05ef4825bbb8e08956df84934a0469` loaded five picks. The
`gh run view --log` output lines 739-748 show five warnings that MySQL wrote
no rows and the corresponding SQLite rows were removed, followed by
`0 recorded, 5 skipped` and `status: ok`. These warnings show that the
description's count of zero error markers does not establish healthy output.

The latest scheduled [run 48558227114, job 149193156793](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48558227114/job/149193156793),
created 2026-12-10 13:36:49 UTC on main SHA
`1bf39a0a1d18ed890f51b8828179452fbddb2e93`, also completed successfully.
Its `gh run view --log` lines 682-691 show the same five-pick, five-warning,
zero-recorded, five-skipped, `status: ok` pattern. These observations do not
establish that unique picks were permanently lost: duplicate or other MySQL
reasons have not been independently ruled out. Log references are line
numbers in the command output, not GitHub's web viewer.

## Actionable fix

Propagate structured failure or partial-write status from the writer and
scanner. Distinguish expected duplicates and legitimate zero-pick results from
actual write and upstream failures. Emit a meaningful annotation or final
failure while allowing independent outcome and commit steps to run, with
focused tests for those cases.

At this check the PR remained open with unknown mergeability, one failed
[actionlint check](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48552464363/job/149172796225),
and CI tests passed. The actionlint failure reports `RA_DB_USER` and
`RA_DB_PASS` structural keys in a separate rapid-validation workflow. No
merge was made.

Tracker row 88 assigns `cross-aggregator` to `hermes-deepseek-flash-psc`,
status DONE. This is a separate PR review; no tracker fields were changed.
