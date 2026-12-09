# ci-tests is green — and half its runs never produce a verdict — 2026-12-09 (wakeup 86)

## Validation (the fix pair works)
Run **48260185768**, head `398cf2fc`, **completed / success**, 14.4 min, both legs, zero failed steps.
Cited from its own log (`1_test (3.11).txt`, step `Run all tests (gating — known-drift quarantined)`):

```
tests/test_holdout_power.py::test_committed_holdout_power_artifact_is_current PASSED [ 49%]
tests/test_panel_filename_guard.py::test_repository_is_clean PASSED      [ 65%]
= 10362 passed, 68 skipped, 87 deselected, 2 xfailed, 1 xpassed, 4 warnings in 409.12s (0:06:49) =
```

The two tests that made this workflow red on ~6 of 10 runs both pass, on both interpreters. Cause pair:
`398cf2fc33e2` (mine, panel-filename marker) + `de83c3654008` (#1744, holdout artifact digest).

**The 60.73% failure rate was a coin flip, exactly as the fixed test says.** In the 20-run sample the same
workflow was green at 06:12, 06:19 and 06:40 and red at 06:26 / 06:27 — all before `de83c365` landed at 06:51.
It flipped on whether `docs/strategy_hub/kyt_preregistrations.json` had moved, not on whether the code worked.

## The finding behind the run count: 9 of 20 runs are `cancelled`
Sampling the last 20 **completed** ci-tests runs:

| conclusion | count |
|---|---|
| success | 9 |
| cancelled | 9 |
| failure | 2 |

**A cancelled run carries no verdict.** For those commits the gate said nothing — and the census counts them as
"runs", which is why 849 runs/7d looked like throughput when roughly half is churn.

Cause, measured from the job timeline of `48260185768`:

| leg | checkout | install | **test step** | coverage |
|---|---|---|---|---|
| 3.11 | 0.42 min | 0.62 min | **6.92 min** | 0.40 min |
| 3.12 | 0.42 min | 0.83 min | **12.00 min** | 0.57 min |

Same 10,362 tests on both; pytest alone 409 s serial. The job's wall clock is `max(legs)` ≈ 14 min, which is
longer than the interval between code merges in this repo — so the next push cancels the run in flight. The
workflow's own header already records this shape (*"~18/19 runs cancelled, CI never a gate"*) for the
path-filter era; the filters fixed the re-trigger storm but not the duration.

## What I changed
Landed **`b2ac0a4d9296`**: matrix `include` with per-leg `xdist`. **3.11 stays serial and authoritative** —
no change in semantics for the leg whose verdict has always been taken seriously. **3.12 runs the same suite
under `-n auto --dist loadfile`**, file-level isolation being what keeps the tree-walking guards
(`panel_filename_guard` 24.7 s, `concurrency_queue_policy` 46.6 s, `workflow_pythonpath` 12.6 s) safe to
parallelise. No Python version leaves coverage.

The justification for parallelising rather than dropping a leg: **0 of the 20 sampled runs had legs that
disagreed** — including both failures, where 3.11 and 3.12 failed identically. The second leg's value is
interpreter coverage, not a second opinion.

## What the next run must show
A green run whose 3.12 test step is materially below 12.00 min, and a total job wall clock low enough that the
next merge does not cancel it. If xdist introduces flakiness, it appears on the 3.12 leg only, and the 3.11
verdict is unaffected — that asymmetry is deliberate.
