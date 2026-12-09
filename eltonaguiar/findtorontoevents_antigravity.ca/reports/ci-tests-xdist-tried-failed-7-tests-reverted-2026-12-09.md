# xdist on ci-tests: tried, failed 7 tests, reverted — 2026-12-09 (wakeup 88)

## What I tried and why
`ci-tests` runs 10,362 tests serially (409 s) on both matrix legs; the job's wall clock is `max(legs)` ≈ 14 min,
against a repo that merges code every ~2 min. 9 of the last 20 completed runs were `cancelled`, i.e. those commits
got no verdict at all. Shortening the slow leg was the only lever that did not remove a Python version.

Landed `b2ac0a4d9296`: 3.11 serial and authoritative, 3.12 with `-n auto --dist loadfile` (`--dist loadfile` so a
test file stays on one worker). Justified by **0 of 20 sampled runs having legs that disagreed**.

## What happened
Run **`48263116277`** (head `3a7ac772`, the first run to carry it that was not cancelled):

| leg | conclusion | test step |
|---|---|---|
| test (3.11) — serial | **success** | ~6.9 min |
| test (3.12, -n auto --dist loadfile) | **failure** | 311 s |

```
plugins: xdist-3.8.0, timeout-2.4.0, platformdirs-4.14.10, cov-7.1.0
created: 2/2 workers
2 workers [10423 items]
= 7 failed, 10355 passed, 68 skipped, 2 xfailed, 1 xpassed in 311.04s (0:05:11) =
```

The seven are cross-file global-state contamination, not ordering within a file:

```
FAILED tests/test_strategy_blocklist_rapid_fire_vsb.py::test_macd_rsi_confluence_kill_unaffected_by_vsb_rollback
  AssertionError: assert 'commodity-inverse-kill' == 'retired-composite'
FAILED tests/test_strategy_blocklist_rapid_fire_vsb.py::test_rsi_bounce_kill_unaffected_by_vsb_rollback
  AssertionError: assert 'commodity-inverse-kill' == 'retired-composite'
```

`is_blocked_pick()` returned a different blocklist reason than the test expects — one test's fixture mutates the
shared strategy blocklist that another worker reads. **This suite assumes a single process.**

## Reverted
`ba4d8dbb5a71`: xdist removed from the install, the matrix returns to `python-version: ['3.11','3.12']`, and the
measurement is recorded in the matrix comment so nobody re-attempts it blind. Job name stays pinned
(`test (${{ matrix.python-version }})`), which is worth keeping so a future matrix key cannot silently rename legs.

## What this bought, honestly
- **The speed win was smaller than the design assumed**: 409 s → 311 s, i.e. **24%**, not the ~50% that would plausibly
  have moved the gate inside the merge interval. Even if it had passed, it would not have solved cancellation.
- **The asymmetric design worked.** The serial leg stayed authoritative and exposed the contamination in the first
  non-cancelled run, 11.6 min after the change landed. Had both legs been parallel, this would have shipped as a
  flaky gate whose failures look like "the tests are bad today".
- **A real defect is now located**: the blocklist tests mutate shared state without restoring it. That is worth fixing
  on its own (it makes the suite order-dependent, which is why serial order matters), and it is the prerequisite for
  ever parallelising this suite.

## Corrected picture of the cancellation problem
Parallelism is not the answer at this size. The remaining options, in order of evidence:
1. Fix the blocklist tests' global-state leakage (defect in its own right; unblocks future parallelism).
2. Reduce what runs on every code push — the suite is 10,362 tests for a repo that merges every ~2 min.
3. Accept cancellation and stop counting cancelled runs as throughput in the census.
