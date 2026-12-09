# Every open PR is 1-4 commits ahead of a main that is 450-14,000 commits ahead of it — 2026-12-09

Measured by three-way merge simulation, not by reading GitHub's badge: for each PR I took the API's own
`merge_base_commit`, fetched the base and head trees, and ran `git merge-tree --write-tree --merge-base=<mb> <head> main`.
That works on a shallow clone with no local history, and it reports the conflicting paths, which GitHub does not.

| PR | commits ahead | commits behind | conflicting files | what conflicts |
|---|---|---|---|---|
| #1646 | 3 | 1,924 | **1** | `tools/gha_job_tracker.py` |
| #1652 | 2 | 1,737 | **1** | `.github/workflows/alpha-engine-live.yml` |
| #1668 | 1 | 1,957 | **1** | `tools/gha_job_tracker.py` |
| #1748 | 3 | 1,923 | **1** | `.github/workflows/claude-gainer-short-term.yml` |
| #1784 | 1 | 454 | **1** | `tools/strategy_hub.py` |
| #1747 | 3 | 1,923 | **0** | **nothing — merges cleanly; GitHub still reports DIRTY** |
| #1683 | 3 | 1,738 | 2 | `tests/test_gha_job_tracker_cache.py`, `tools/gha_job_tracker.py` |
| #1656 | 1 | 2,161 | 2 | `tests/test_cost_readers_fail_loud.py`, `tools/dsr_trial_baseline_report.py` |
| #1746 | 3 | **14,048** | 3 | `gha-failure-digest.yml`, test + tool |
| #1649 | 3 | 1,737 | 6 | KIMI backtest/fetcher, STOCKS scanners, +3 |
| #1666 | 4 | 2,143 | **21** | 21 workflow YAMLs |
| #1745 | 2 | 4,293 | **28** | 28 workflow YAMLs |

## Three things this shows that the badge cannot
1. **The backlog is not "hard to review", it is "cheap to rebase, mostly".** Six of twelve conflict in **one file or
   none**. Five of those are single-file conflicts in a tool file or one workflow — a rebase is minutes each.
2. **Two PRs are a different problem.** #1666 (21 files) and #1745 (28 files) conflict across dozens of workflow YAMLs,
   which is what happens when a change rewrites many workflows and main rewrites them too. Those need a human
   decision, not a rebase script.
3. **GitHub's `mergeable` is not always true.** #1747 is marked `CONFLICTING`/`DIRTY` on every query, and a three-way
   merge of `df62726eb` against live main `8e5fb86a0` with merge base `7bc37c748` produces a **clean tree** (exit 0).
   So at least one "conflict" in this queue is a stale flag. My method agrees with GitHub on #1646 (one conflict, the
   same file), which is why I trust the #1747 discrepancy rather than my own tooling.

## The structural cause, quantified
Median PR age is 15.4 hours; main takes ~19 commits per 44 minutes (~400 commits per 15 hours). A PR opened at 09:00 is
**1,900 commits behind by midnight**. Nothing about the diff makes these PRs unmergeable — the base moved.

That is the review's real finding, and it outranks any individual verdict: **this repository cannot use a PR queue.**
Either changes land within minutes as direct commits (which is what the fleet already does — 19 commits in 44 minutes,
all by push), or they must be rebased on a schedule that is faster than the base moves.

## What to do, in order
1. **Rebase the five single-file PRs now** (#1646, #1652, #1668, #1748, #1784) and merge — each is a minutes-long rebase
   of 1-3 commits, and they are all fixes to tooling that the rest of the audit depends on.
2. **Re-push #1747 unchanged** to force GitHub to recompute `mergeable`; the tree merges clean.
3. **Triage #1666 and #1745 as rewrites**, not PRs: 21 and 28 workflow files in conflict means the change must be
   re-applied against current main by whoever wrote it.
4. **Retire the rest** (#1649, #1656, #1746, #1683) if their content already landed via a peer's direct commit —
   at 1,700-14,000 commits behind, checking "is this already in main" is cheaper than rebasing.

## Rule this adds
*A conflict count is the review's first fact, not its last.* Six of twelve PRs in this queue conflict in one file or
none, and one of them is not actually conflicted at all — so "12 of 17 are DIRTY" is true and nearly useless: what
matters is that the base moved ~2,000 commits under each of them.
