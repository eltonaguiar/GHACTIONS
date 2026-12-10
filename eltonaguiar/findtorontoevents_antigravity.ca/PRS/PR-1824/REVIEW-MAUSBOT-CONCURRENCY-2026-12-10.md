# PR 1824 partial workflow review — 2026-12-10

Review only; no workflow fix or merge. Inspected at 04:57 UTC, head
`b44b6f15d2b19b5099b80de166c76fbada7aef2a`.
[PR #1824](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1824)
is open and GitHub reports mergeable=false, mergeable_state=dirty. The head
had zero check runs when queried; this does not establish that checks pass.

## Finding

The PR changes the panel filename guard from a ref-specific concurrency group
to the constant `panel-filename-guard-main` with `cancel-in-progress: true`.
The guard runs on pull requests, main pushes and manual dispatches:
[workflow lines 9–32 at the PR head](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b44b6f15d2b19b5099b80de166c76fbada7aef2a/.github/workflows/panel-filename-guard.yml#L9-L32).
When this revision runs, a new run can cancel an unrelated pull request's or
main's guard. Scope the concurrency group by ref or pull request so only
superseded runs for the same change cancel one another, then test concurrent
PR and main runs.

The diff also converts many audit-dashboard sidecars from non-fatal to fatal;
that can stop downstream work when a sidecar fails. This is a consequential
behavior change requiring separate review, not a verified defect.
The PR contains many other files and this is not a complete PR review.
