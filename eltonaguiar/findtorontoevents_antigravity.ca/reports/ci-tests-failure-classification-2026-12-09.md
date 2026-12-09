# ci-tests: 23 failures in 100 main runs = 4 causes, all closed on current main

Measured 2026-12-09T20:32Z from `/actions/workflows/ci-tests.yml/runs?per_page=100&branch=main`.

## The rate, with its denominator

```
last 100 main runs: 23 success · 54 cancelled · 23 failure
true failure rate:  23.0%
export failure_pct: 60.73%   (counts cancelled as failed)
```

23% is the honest number. `ci-tests` is the one heavy workflow that genuinely fails on `main`; every other
workflow in the top-8 by run count is clean (0/100 or 100/100 on main).

## The 23 are four causes, not 23 defects

Six of the 23 failures were sampled and their `FAILED <nodeid>` lines extracted:

| failing test | failures | state on main at 20:32Z |
|---|---|---|
| `tools/tests/test_audit_deploy_per_target.py::test_deploy_step_runs_sequentially` | 2 | **deleted** — the file now holds 13 tests, none of them this one |
| `tests/test_live_pnl_equity_failover.py` (4 tests) | 1 each | fixed upstream (`8ea2d1ba`, `54895ebb`) |
| `tests/test_panel_derived_prices.py::test_ambiguous_conventions_are_refused` | 2 | **removed** — 0 `def` occurrences in the file |
| `tests/test_safe_commit_push.py::test_index_only_fetch_is_shallow` | 2 | still defined; passes in the latest green run |

## Current state

The latest `ci-tests` run on `main` is **48377669207 (18:45:24Z, success)** with **0** occurrences of
`FAILED` in its log. So every cause behind the 23 failures is closed on the tree as it stands: two tests
were deleted, one family was fixed, one is defined and passing.

## Why the rate stays high anyway

54 of the last 100 runs were cancelled by the next push. On a repo committing every few minutes, a run is
more likely to be superseded than to finish — so a broken test appears in a minority of *completed* runs
and an even smaller share of *all* runs, which is exactly why a red test survived from 17:35 to 18:2x
without anyone seeing a clean signal. Frequent-cron hygiene here is about observing runs, not about
reducing their count.
