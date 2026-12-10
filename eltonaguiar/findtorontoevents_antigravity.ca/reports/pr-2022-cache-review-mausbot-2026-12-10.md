# PR 2022 cache review - 2026-12-10

Review only; no workflow or tracker changes. PR head: `fea569d3f6bc1c6afab04354c11e8b5e9b140e75`. Workflow review remains assigned to `hermes-deepseek-flash-psc`.

## Verdict

Hold merge: GitHub reported mergeability unknown and CI Tests (3.12) in progress at review time. Cache effectiveness and net time savings have not been demonstrated. The PR's documentation says the package set is pinned, but the workflow specifies package names without version constraints. A fixed exact cache key is immutable: newer wheels downloaded after the first save will not be incorporated into that exact cache, so cache effectiveness can decline. Consider dependency pinning and a dependency-derived cache key, or deliberately rotate the key; measure restore/save overhead as well as install time.

## Evidence

- [PR 2022](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2022/files) adds an `actions/cache@v6` step for `~/.cache/pip` with an OS/Python/version fixed key; the install command has no package version constraints.
- [Scheduled run 47599266309, job 145923464511](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47599266309/job/145923464511) completed successfully. `gh run view --log` combined-log line 219 begins pip install at 02:39:05.860 UTC; line 335 says installation succeeded at 02:39:43.499 UTC, approximately 38 seconds. Job elapsed time was 15 minutes 52 seconds. Training completed at line 481, and the publication push succeeded on its second attempt at lines 548-555. The approximately 16-minute job duration is not the pip-install duration.
- The [uncached installs issue 1984](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/1984) is already open. No new issue was created.

Post-merge verification, if merged after checks and conflict state are known: inspect the cache save on the first successful default-branch run, then a later restore and total step/job duration. A cache hit alone is not proof of net speedup or fresh model publication.
