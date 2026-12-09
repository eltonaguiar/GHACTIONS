# workflow-pythonpath-guard — GREEN_VERIFIED

**Run:** 48367252514 (2026-12-09T17:54:01Z, `push` on `main`, conclusion: success)
**State:** active; triggers `pull_request` on `.github/workflows/**` + `push` to `main` on the same paths.

## What it does, and why it exists

The workflow header states the defect it was built for: a step running `python path/to/script.py` from a
package directory only imports that package when the repo root is on `sys.path`; without it the step prints
`No module named '<pkg>'` and **skips its work while the job stays green** — "master-picks-health ran that
way on every main run today". `ci-tests` carries the same assertion but only triggers on Python/test paths,
so a PR touching only workflows never runs it — "which is how four violations reached main".

## Cited log

```
repo-package-as-script guard: 642 invocation(s) checked, 0 violation(s)
```

642 invocations is a population, not a sample: the guard enumerated every `python <pkg>/…script.py`
invocation in the workflow set and found none missing the sys.path bootstrap.

## Proof the guard can fail

A guard that has only ever printed zero is indistinguishable from one that cannot see anything. Two checks
close that:

- `tools/check_workflow_pythonpath.py` ends with `return 1 if result["violations"] else 0` — a violation is
  a non-zero exit, not a warning.
- `tests/test_workflow_pythonpath.py` (9,207 B, 13 tests) includes
  `test_real_repository_guard_fails_when_pythonpath_is_stripped` and `test_cli_exit_codes`, so the failure
  path is exercised on the real repository, not only on fixtures.

## Verdict

GREEN_VERIFIED: run success, a counted side effect (642 invocations), no masked step, and the ability to
fail demonstrated in code and tests. This is the shape the other 400+ rows should be judged by.

## What the next run must show

`0 violation(s)` with a non-zero invocation count. If the count drops to 0, the enumeration broke — treat
that as a failure even though the exit code is 0.
