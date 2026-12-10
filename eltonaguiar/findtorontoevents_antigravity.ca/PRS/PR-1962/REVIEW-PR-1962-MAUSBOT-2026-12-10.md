# PR 1962: walk-forward pip cache

Reviewed 2026-12-10, PR head `0bf62f1d74f604cab1bbbe0d2f60487b2801b377`.
Verdict: do not merge while the secret scan is failing and CI is incomplete.
This is a review only; no workflow fix was made.

## Claimed defect and main

The PR adds a pip cache to reduce repeated installs. Main currently runs
`pip install` without a pip cache step:
[`walk-forward-backtest.yml` lines 38-51](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/main/.github/workflows/walk-forward-backtest.yml#L38-L51).
The latest scheduled run, [47627377988](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47627377988),
succeeded on 2026-12-06. Its job metadata shows dependency installation took
16 seconds, while the backtest step took 320 seconds. Log line 386 says the
backtest report was saved; this does not independently validate its contents.
The eventual time saved by caching has not been measured.

## Does it fix it?

It adds `actions/cache` for `~/.cache/pip` before installation
([head lines 44-61](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/blob/0bf62f1d74f604cab1bbbe0d2f60487b2801b377/.github/workflows/walk-forward-backtest.yml#L44-L61)).
No successful post-merge scheduled run exists to verify a cache hit or benefit.
The fixed cache key will not refresh an existing cache on an exact hit. As
the unpinned package versions evolve, new downloads from subsequent runs
cannot be added to that existing cache. Use an appropriately rotating key,
or a dependency lockfile hash plus a time rotation if tracking unpinned
releases is intentional; compare actual restore/save cost against the
16-second baseline.

## Risks and checks

The [PR secret scan](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48516697722/job/149048535035)
failed: `gh run view 48516697722 --log-failed` lines 33-36 identify rule
`generic-api-key` at the new cache key on line 50; lines 47 and 59 report one
finding. The visible value is a static cache identifier, not a credential,
so this appears to be a scanner false positive, but the failing protection
must be resolved through normal review rather than bypassed. The scanner
also could not write its PR comment because the integration lacked access.
On the later check, GitHub reported the PR mergeable but unstable, with the
secret scan still failing and no other non-successful checks reported.

The latest workflow run of any event, [48284701349](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48284701349),
failed on 2026-12-09; GitHub returned zero jobs and no available run log.
Its cause is unknown, and it is not evidence that the new cache caused it.

## Duplicate

`duplicate_of: null` based on current main and the open-PR file list checked
on 2026-12-10: PR 1962 was the only open PR changing this workflow.

Recommended next steps: resolve the scanner finding without weakening the
secret guard, consider cache rotation, and wait for all required checks and
known mergeability before considering merge.
