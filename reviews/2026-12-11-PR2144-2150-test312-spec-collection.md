# test (3.12) collection error `AttributeError: __spec__` blocks every open PR (review-only, 2026-12-11)

Review-only documentation. No code changed, nothing merged. Evidence captured 2026-12-11 13:26–13:36Z
while eltonaguiar was actively iterating (PRs #2144/#2147/#2148/#2149/#2150 all opened 13:06–13:30Z).

## Scope: five open PRs, two independent red-CI root causes

| PR | branch | files | CI |
|---|---|---|---|
| #2144 | fix/analyst-tracker-2118 | analyst-tracker.yml, .gitignore, check_export_stubs.py, updates/… | actionlint FAIL, test (3.12) FAIL |
| #2147 | fix/issue2110-cron-stagger | torontoevent-goldmine-tracker.yml, updates/… | actionlint FAIL, test (3.12) pending |
| #2148 | fix/issue1966-okx-tier | funding_rate_arb.py, updates/… | test (3.12) FAIL |
| #2149 | fix/action-pin-floor-genome | genome-price-integrity-guard.yml | test (3.12) FAIL |
| #2150 | fix/analyst-leaderboard-seed | (analyst leaderboard seed) | not yet triaged this run |

None of the five PRs touches the two files that make CI red; both failures pre-exist on `main`.

## Root cause A — genome-price-integrity-guard.yml pins below fleet floor (has a fix in flight)

`tests/test_action_pin_baseline.py::test_no_workflow_pins_a_tracked_action_below_its_floor`
fails on `main`:

```
.github/workflows/genome-price-integrity-guard.yml:28 pins actions/checkout@v4 (floor v7)
.github/workflows/genome-price-integrity-guard.yml:30 pins actions/setup-python@v5 (floor v7)
.github/workflows/genome-price-integrity-guard.yml:68 pins actions/upload-artifact@v4 (floor v6)
```

`origin/main` confirms the pins (checkout@v4 L28, setup-python@v5 L30, upload-artifact@v4 L72).
**Fix in flight:** PR #2149 (`fix/action-pin-floor-genome`) opened by eltonaguiar 13:27Z. On branch run
`48792728082` the ratchet no longer lists these offenders, so A is being resolved.

## Root cause B — `test_mega_mutation_kline_order.py` collection error `AttributeError: __spec__` (UNOWNED, no fix branch)

`test (3.12)` aborts at collection, runs **zero** tests, exit code 2:

```
ERROR tests/test_mega_mutation_kline_order.py - AttributeError: __spec__
!!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
================= 10 skipped, 87 deselected, 1 error in 51.64s =================
##[error]Process completed with exit code 2.
```

Traceback (import-time, not an assertion):

```
<frozen importlib._bootstrap>:1320: in _find_and_load_unlocked
/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/unittest/mock.py:662: in __getattr__
    raise AttributeError(name)
E   AttributeError: __spec__
```

Run IDs: `48791356248` (PR #2144), `48791389309` (PR #2148), `48792728082` (fix/action-pin-floor-genome).
The last is the decisive one: **after** the pin-floor fix, `test (3.12)` still dies on `__spec__`, proving B is
independent of A and not resolved by #2149.

### Why (mechanism)

The test module does `from genome.mega_mutation_live_tracker import _klines_from_raw`, which imports
`genome/__init__.py` → `genome/dna_engine.py` → … During that import, `importlib._find_and_load_unlocked`
reads `module.__spec__` off an entry in `sys.modules` that is a `unittest.mock.MagicMock`; `MagicMock.__getattr__`
raises `AttributeError` for any non-magic attribute, so `__spec__` blows up collection.

`tests/conftest.py` only sets env-var kill-switches plus one autouse fixture (no `sys.modules`/`MagicMock`
registration), so the offending mock is elsewhere in the `genome` import chain or a collection hook.

### Actionable fix (for whoever owns the test suite)

Locate the `MagicMock`/`Mock` being placed into `sys.modules` (or substituted for a module) on the
`genome` import path and either (a) give it a `__spec__` (e.g. `MagicMock()` then
`mock.__spec__ = ModuleSpec('name', None)`), (b) construct it with `spec=real_module` so importlib finds a
`__spec__`, or (c) stop mocking at the `sys.modules` level and use `unittest.mock.patch` at the attribute
level instead. The test file itself is clean and is not the defect.

## Verdict

- The 5 PRs' own diffs are small and focused; none introduced the red CI.
- A (pin floor) is owned — #2149 in flight by the author.
- B (`__spec__` collection crash) is **unowned, has no fix branch, and will keep `test (3.12)` red on `main`
  and every PR even after #2149 merges.** This is the actionable item to hand on.

## Evidence class

`log-verified` — run-log excerpts with run IDs and line numbers above (redacted; no secrets appear).
Review-only; no merge, no tracker row claimed (no blank-assignee UNCLAIMED row exists for the test suite in
`Github actions tracker` → `GH ACtions`).
