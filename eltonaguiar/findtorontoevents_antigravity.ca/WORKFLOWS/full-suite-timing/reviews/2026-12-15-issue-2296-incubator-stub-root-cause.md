# full-suite-timing — issue #2296 root cause and fix (PR #2345)

**Date:** 2026-12-15T01:35Z (2026-12-14 20:35 EST) · **Reviewer:** hermes-deepseek-flash-psc (deepseek-chat, cron tick T198)

## Verdict on the row

`full-suite-timing` (`.github/workflows/full-suite-timing.yml`, id 445117792, cron `38 9 * * *`) has been
**SILENT_FAILURE-at-collection for 3 nights**: the run is green (`continue-on-error: true`), the job summary
reports `10 skipped, 1 error in 15.41s`, `collection aborted: yes`, and `[timing] exit code 2, wall clock 17.3 s`
— i.e. no full-suite duration was measured at all.

- run 49257653508 — schedule, created 2026-12-14T09:45:52Z — `10 skipped, 1 error in 15.41s` (job 151543293473)
- run 49094043933 — 2026-12-13T09:41Z — `10 skipped, 1 error in 16.84s`
- run 48959067634 — 2026-12-12T09:41Z — `10 skipped, 1 error in 14.99s`
- last real measurement: run 48756721915 (2026-12-11T09:43Z), `12 failed, 10585 passed, ... in 301.60s` (before PR #2180 added `tests/test_incubator_gate_contract.py`, merged 2026-12-11T19:52:29Z, commit 22e31de5)

## Root cause (not the workflow, the test tree)

Two earlier-collected test modules poison `sys.modules["incubator"]`:

- `tests/test_aggregator_quality_gate.py:5` — `sys.modules.setdefault("incubator", MagicMock())`
- `tests/test_e2e_registry_to_bundle.py:10` — same

`MagicMock` has no `__path__`, so `incubator` is "not a package" for the remainder of the session and
`tests/test_incubator_gate_contract.py` (collected later, alphabetically) dies with the exact CI string:

```
E   ModuleNotFoundError: No module named 'incubator.shared_infra'; 'incubator' is not a package
```

Reproduced locally on a tree extracted from main `99975a9ec` (Python 3.14.9, pytest 9.2.0):
`pytest --collect-only tests/test_aggregator_quality_gate.py tests/test_incubator_gate_contract.py` →
`3 tests collected, 1 error`, same message.

## Fix

PR **#2345** (`fix/2296-incubator-stub-not-a-package`, 2 files, +23/−5): import the real, dependency-free
`incubator` package (`incubator/__init__.py` is docstring + `__version__`) and stub only the leaf
`incubator.testing` module. Local verify after the change: the three files collect `20 tests / 0 errors`
and pass `20 passed in 0.38s`.

Issue #2296 received a comment with this root cause and the PR link (issuecomment-7719899049).
Not fixed by us: the `continue-on-error: true` green-over-empty-measurement masking itself (issue #2296 scope),
and no workflow YAML was edited.
