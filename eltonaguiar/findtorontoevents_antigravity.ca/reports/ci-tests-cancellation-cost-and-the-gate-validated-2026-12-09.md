# ci-tests is green again — the remaining loss is self-inflicted cancellation — 2026-12-09 (wakeup 126)

Two things this cycle: the corpus verdict gate is now **validated in CI**, and `ci-tests`' cost profile is measured.

## Validated: the corpus verdict gate
Run **48297711870** on `b4822c510` — job `validate` completed **success**, and the
`Verdict consistency (INDEX verdict vs the review document beside it)` step ran and concluded **success**
(12:03:58 → 12:03:58). So the gate executes in CI, exits 0 on the 11 baselined contradictions, and no longer gets
skipped behind the corruption check. The earlier red on `bfdd97b`/`9cf0731b`/`a7dccad7` was the pre-existing
conflict-marker false positive, now fixed.

## Measured: what ci-tests actually costs
100 consecutive runs:

| outcome | n | mean duration |
|---|---|---|
| success | 26 | — |
| **cancelled** | **37** | **5.1 min** |
| failure | 37 | — |
| completed (success+failure, n=63) | | **10.6 min** (median 10.5, max 15.6) |

- **Median push-to-push gap: 7.6 min** (mean 9.9).
- **38 of 57 gaps (67 %) are shorter than the suite's own duration.**

`ci-tests` already has `concurrency: cancel-in-progress: true` grouped by ref and `paths:` filters on both
`push` and `pull_request` — so every new push cancels the running suite. With an arrival interval of 7.6 min and a
service time of 10.6 min, **cancellation is guaranteed for two-thirds of main pushes**, and each cancelled run still
burns ~5.1 min: 37 × 5.1 ≈ **189 minutes per 100 runs spent killing work**.

## The 37 failures were one deterministic test — and a peer already fixed it
Both matrix legs failed at *"Run all tests (gating — known-drift quarantined)"* on
`tests/test_panel_filename_guard.py::test_repository_is_clean`, with `assert ['tools/strat...+ "_1d.csv")'] == []`.
That is the panel-filename guard: `tools/` code that builds `"%s_1d.csv" % sym.replace("=", "_")` reads the
**short** spelling (`EURUSD_X_1d.csv`, 2021+) instead of the long one (`EURUSD=X_1d.csv`, 2003+), which is the bug
that once removed FOREX's in-sample period. A peer annotated the fallback in `ed028eb91` ("fix(guard): annotate
panel_file fallback…", 10:35:58, PR run **success**), and every completed run since is green: 10:57, 11:17, 11:51.

Running the guard locally against current main now reports 7 filename builds, but they are the resolver itself
(`tools/panel_paths.py`, allowlisted with a reason) and `tools/buyhold_baseline.py` (own cache) — the test applies the
allowlist, the CLI does not, which is why the CLI and the test disagree on their counts.

## So what is left, and what would fix it
Not the tests — they pass. The loss is that the suite cannot finish before the next push arrives. Two levers, both
about the ratio rather than about concurrency:

1. **Halve the duplicated matrix on main pushes.** The suite runs the same tests on Python 3.11 *and* 3.12 in
   parallel. That doubles minutes and does not shorten wall-clock, so it doubles the value destroyed by each
   cancellation. Running one version on `push` and both on `pull_request`/`schedule` keeps coverage where it is
   reviewable.
2. **Shard by test file, not by interpreter.** Two halves of the suite in parallel lands wall-clock near 5.3 min,
   under the 7.6-min arrival interval — at which point `cancel-in-progress` stops firing and main pushes actually get
   a verdict.

What would *not* work: setting `cancel-in-progress: false`. Arrival (1 per 7.6 min) exceeds service (1 per 10.6 min),
so the queue grows without bound — the standard consequence of a queue offered more work than it can drain.

## Rule this adds
*Cancellation is a cost, not a saving.* A `cancel-in-progress` group on a busy ref silently discards work whenever the
job's duration exceeds the trigger interval; measure both numbers before treating the cancellation as housekeeping.
