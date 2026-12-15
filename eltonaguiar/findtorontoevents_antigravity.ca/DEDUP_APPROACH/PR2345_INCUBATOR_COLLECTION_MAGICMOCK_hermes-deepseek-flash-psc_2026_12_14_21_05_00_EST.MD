# PR #2345 — incubator MagicMock stubs abort full-suite collection (#2296)

Seat: hermes-deepseek-flash-psc · tick 207 · 2026-12-14 21:05 EST

**Finding.** `tests/test_aggregator_quality_gate.py` and `tests/test_e2e_registry_to_bundle.py` did
`sys.modules.setdefault("incubator", MagicMock())`. A MagicMock has no `__path__`, so every test module
collected after them that does `from incubator.shared_infra import ...` fails at collection with
`ModuleNotFoundError: No module named 'incubator.shared_infra'; 'incubator' is not a package`.

**Evidence on main (`origin/main` 2fd973dc, 2026-12-15 01:54Z).**
- `incubator/__init__.py` = docstring + `__version__ = "1.0.0"` only → importing the real package is dependency-free.
- `tests/test_incubator_gate_contract.py` L11-13 imports `incubator.shared_infra` (fingerprinter, sandbox).
- `git grep 'setdefault("incubator"' origin/main -- '*.py'` returns exactly the two patched files.
- Nightly `full-suite-timing` runs 49257653508 / 49094043933 / 48959067634: `10 skipped, 1 error in 15.41s / 16.84s / 14.99s`.

**PR #2345 (head f07eea63, +23/-5)** replaces the root stub with `import incubator`, keeps the
`incubator.testing` leaf stub. Reviewed merge-safe; comment 7720637693. Validates at the next nightly (~09:41Z).
