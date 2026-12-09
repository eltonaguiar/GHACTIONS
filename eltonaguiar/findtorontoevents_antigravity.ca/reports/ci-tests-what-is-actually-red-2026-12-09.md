# ci-tests: what is actually red, and it is not "60.73% failure" — 2026-12-09 (wakeup 3)

Mined the last 40 ci-tests runs and the failed-step logs of every failing one.

## The headline number is misleading

| event | success | failure | cancelled | other |
|---|---|---|---|---|
| push | 1 | **1** | **14** | 1 in-progress |
| pull_request | 10 | **7** | 4 | — |
| schedule | 1 | 0 | 0 | — |
| workflow_dispatch | 1 | 0 | 0 | — |

**On push, almost nothing fails — it gets cancelled** (14 of 17). The failures are
**pull_request-driven: 7 of the 8 failing runs**. So "ci-tests fails 60.73%" describes the usage
export's mix; it does not mean the suite is broken on main. The two real problems are different:
1. push runs being cancelled in bulk (concurrency), and
2. PR runs failing on **workflow-invariant contract tests**.

## Where the PR failures come from (8 failing runs sampled, 22 failing test ids)

| count | test |
|---|---|
| **5x** | `tests/test_workflow_pythonpath.py::test_real_repository_guard_fails_when_pythonpath_is_stripped` |
| **4x** | `tests/test_run_movies_refresh.py::test_only_one_daily_movie_database_schedule_remains` |
| **4x** | `tests/test_gha_dead_endpoint_guard.py::test_retired_workflows_are_not_scanned` |
| 4x | `tests/test_gha_dead_endpoint_guard.py::test_retired_daily_refresh_and_quick_picks_exist` |
| 1x | `tests/test_prereg_bar.py::test_missing_denominator_exits_nonzero_and_publishes_unknown` |
| 1x | `tests/test_action_pin_baseline.py::test_no_workflow_pins_a_tracked_action_below_its_floor` |

Every one of these asserts a property of **`.github/workflows/` itself**. A PR that edits a
workflow therefore breaks the estate's own invariants — which is precisely the class of PR open
right now (#1726 Protected Path Guard, #1721 fredapi install, #1647 sys.path, #1652 clear 339
workflow logs).

## The one genuine main failure — and it is a test-design defect

Run `48217150313` (push to main, 02:57Z), both 3.11 and 3.12:
```
FAILED tests/test_workflow_pythonpath.py::test_real_repository_guard_fails_when_pythonpath_is_stripped
E   AssertionError: repo-package-as-script guard: 1 invocation(s) checked, 0 violation(s)
E   assert 0 == 1
```
Read it carefully: the test requires the **live repository to contain at least one bad invocation**
so it can prove the guard catches it. Somebody fixed the last such invocation (the
`sys.path` / repo-package-as-script work), so the fixture is gone and the test now fails *because
the repo got better*.

**That is the same assertion-inverted-on-success shape this repo keeps hitting.** The fix is to
make the guard test build its own synthetic fixture (a tmp_path file containing the bad pattern)
instead of depending on a real violation existing. Until then, main is red for a passing reason,
and 5 of the 8 PR failures share that cause.

## Five of eight failing runs are not attributable to any open PR

| branch | PR |
|---|---|
| fix/gha-active-picks-xauusd-and-discor | #1724 |
| fix/prereg-guard-rebased-20261209 | #1723 |
| fix/workflow-pythonpath-v2 (x2) | **none open** |
| review/picks-methodology-2026-12-06 | **none open** |
| fix/gha-findings-wave2-20261208 | **none open** |
| fix/gha-tracker-retire-deleted-workflo | **none open** |

Those branches still push and still burn a full suite (16.6 min) with no PR to land them. Of the
first 100 branches returned by the API, only 19 have an open PR — the rest are candidates for
deletion, and each one that still receives a push costs a full ci-tests run.

## Actions, in order of value
1. **Fix `test_real_repository_guard_fails_when_pythonpath_is_stripped`** to use a synthetic
   fixture. One test edit clears main's only real red and 5 of the 8 PR failures.
2. Decide the movies-schedule and dead-endpoint invariants: either the tests are stale (the
   workflows they describe were retired/deleted) or the PRs are genuinely violating them. Both
   fail 4x, so one of the two is wrong in every case.
3. Stop the stale branches from pushing: delete the ones with no PR, or gate CI on
   `pull_request` only, so a branch push does not run the gating suite.
4. The 14 cancelled push runs are a separate concurrency question, not a test problem.


## CORRECTION (2026-12-09, wakeup 4): the push cancellations are BY DESIGN

I wrote in the wakeup-3 report that ci-tests' push runs being "cancelled in bulk" was a
concurrency question worth fixing. Reading the workflow's own `concurrency:` block shows that is
wrong — it is a deliberate, documented decision:

```yaml
group: ci-tests-${{ (github.event_name == 'workflow_dispatch' || github.event_name == 'schedule')
                    && github.sha || github.ref }}
cancel-in-progress: true
# 2026-12-08T21:57Z reversal of the same-day `queue: max` decision. With
# cancel-in-progress: false + queue: max ELEVEN `pending` runs on main sat with ZERO jobs
# behind a single 38-minute holder, so the tip's "CI Tests" check could never complete...
# The suite is 8.3-8.4 min while code merges landed every 2-12 min: the queue grew faster
# than it drained. main is linear, so the tip commit's tree already contains every earlier
# commit's change - a superseded commit's verdict gates nothing. Latest wins.
```
Dispatch and schedule are keyed per **sha**, so a verification run can neither cancel a push run
nor be cancelled by one. That is the correct way to validate a fix on main.

Measured over the last 50 runs:

| event | success | failure | cancelled |
|---|---|---|---|
| push | 1 | **1** | **15** |
| pull_request | 10 | **16** | 4 |

So: push cancellation is design; the **real** signal is the 16 pull_request failures, and the
corpus's "60.73% failure" is that PR population, not a broken main.


## Wakeup 5b — the other two dominant PR failures are NOT the same defect

Checked main directly (`git/trees/main?recursive=1`): **444 workflow files, 15 `.disabled`**, and
every artifact the two failing tests assert is present —
`daily-stock-refresh.yml.disabled`, `track-quick-picks.yml.disabled`, `fetch-movies-v3.yml`,
`fetch-movies.yml` (only `kimi-fetch-movies.yml` is absent, which that test already handles).

So unlike the pythonpath test, these two **pass on main**:

| test | fails on main? | verdict |
|---|---|---|
| `test_real_repository_guard_fails_when_pythonpath_is_stripped` | **YES** (fixed, 87669c43) | stale premise — asserted a bug existed |
| `test_only_one_daily_movie_database_schedule_remains` | no | legitimate estate invariant; PRs that change movie schedules must update it |
| `test_retired_workflows_are_not_scanned` | no | legitimate estate invariant (needs ≥1 `.disabled` on disk) |
| `test_retired_daily_refresh_and_quick_picks_exist` | no | asserts two specific `.disabled` files exist |

**Conclusion:** only one of the three was a defect. The other two are the estate enforcing its own
contract — a PR that retires a workflow or moves a schedule *should* have to update the invariant.
That is a coupling cost, not a bug, and it should not be "fixed" by synthesising fixtures; doing so
would stop the repo from noticing when someone retires a workflow without saying so.
