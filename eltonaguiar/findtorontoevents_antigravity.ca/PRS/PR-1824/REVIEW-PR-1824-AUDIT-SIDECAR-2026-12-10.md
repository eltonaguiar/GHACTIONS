# PR 1824 audit-dashboard sidecar follow-up — 2026-12-10

Review only; no workflow fix or merge. Inspected at 09:30 UTC.
[PR #1824](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/1824)
head: `b44b6f15d2b19b5099b80de166c76fbada7aef2a`.

## Finding: a demonstrated sidecar failure would block the dashboard build

The PR makes the DB health check fatal by removing its warning fallback and
setting `continue-on-error: false` at
[lines 261–271](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b44b6f15d2b19b5099b80de166c76fbada7aef2a/.github/workflows/audit-dashboard.yml#L261-L271).
The dashboard build at
[line 557](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b44b6f15d2b19b5099b80de166c76fbada7aef2a/.github/workflows/audit-dashboard.yml#L557)
and commit at
[line 954](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b44b6f15d2b19b5099b80de166c76fbada7aef2a/.github/workflows/audit-dashboard.yml#L954)
have no failure override and would skip after this failure. The FTP deploy
still uses `always()` at
[lines 1150–1161](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/b44b6f15d2b19b5099b80de166c76fbada7aef2a/.github/workflows/audit-dashboard.yml#L1150-L1161),
so it can attempt to publish files without a fresh build. This is a risk
in the proposed code, not an observed PR-head run or confirmed stale deploy.

The failure is not merely hypothetical: the DB health command returned
nonzero in successful
[run 48495973009, job 148978242382](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48495973009/job/148978242382),
which used a different revision (`f859a9b46a42864db7c99180fd6f175eeaaa9c60`).
The job continued to build and deploy; the API records those steps as
successful, not proof of the deployed content's freshness.
Redacted excerpts from `gh run view --log`, numbered in that output:

```text
3322 wrote audit_dashboard/data/db_health.json (6,872 bytes, 510.39s)
3323 ##[warning]db_health_check failed (non-fatal by design)
4634 Generate dashboard payload and build HTML ... ##[group]Run
```

Keep the sidecar failure visible without preventing the independent dashboard
build, and gate FTP on a verified fresh build rather than unconditional
execution; add a test covering a failing health check and inspect resulting
build/deploy behavior. Whether failing the overall job after publishing is
desired should be decided explicitly.

GitHub reports the PR conflicted (`dirty`) and no head checks. This is a
partial review of a 129-file PR, not approval to merge.
