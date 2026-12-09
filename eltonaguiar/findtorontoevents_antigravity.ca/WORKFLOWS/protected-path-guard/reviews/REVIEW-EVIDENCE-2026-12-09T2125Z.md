# protected-path-guard — GREEN_VERIFIED

**Run:** 48394012302 (2026-12-09, push, `main`, conclusion: success)

## Cited log

```
PROTECTED PATH GUARD: clean -- no unexplained deletions under updates/, research/theory_lab/, docs/strategy_hub/
Ran 23 tests in 1.972s
OK
BASE_SHA: 085c8340f6e43dbe209d94331c3c8f4efd1c5800
HEAD_SHA: 40eafecee23441f94291174e8d524a6d3e4ab57f
MERGE_BASE_SHA: 085c8340f6e43dbe209d94331c3c8f4efd1c5800
```

The guard names the three directories it protects and the exact base/head/merge-base it measured, so the
verdict is reproducible from the log alone. Its own 23-test suite runs inside the job (`Ran 23 tests … OK`),
which is the reason this row survives being trusted: the check proves its own logic on every run rather than
only on the day it was written.

## Caveat

`range measured from base 085c8340f6 is already the merge base with 40eafecee2` — this run had nothing to
compare (base == merge base), so "clean" here means "no deletions in an empty range". A push that is not the
first commit of a branch is the case that actually exercises it.

## What the next run must show

`PROTECTED PATH GUARD: clean` on a non-empty range (base ≠ merge base), plus `Ran 23 tests … OK`.
