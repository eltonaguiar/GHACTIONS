# 2026-12-10T09:30Z — `ci-tests` is green on main; it was two `sys.path` defects, not one

## Measured, not assumed

Before touching anything, the largest waste line in the corpus was re-measured against the live API: **`ci-tests` ran ≥100
times in 48h** (~10.5 min each) with **20 failures, 21 cancelled, 57 success**. A 20% failure rate on the gate that runs
747 tests is not noise, and the shape of the failure matters more than the count.

## Defect 1 — `from utils import` cannot beat a loaded module

Push run `48510850913` (sha `f73e5cbb`):

```
ERROR collecting tests/test_hmm_regime_ingest_payload.py
E   ImportError: cannot import name 'post_to_api' from 'utils' (.../utils/__init__.py)
```

`scripts/hmm_regime.py` prepended its own directory before `from utils import post_to_api`. That works for
`python scripts/hmm_regime.py` but not when pytest imports `scripts.hmm_regime`: `from utils import …` consults
`sys.modules['utils']` **before** `sys.path`, and the repo-root `utils` package (a docstring) was already loaded.
Prepending cannot displace a loaded module — which is also why it was intermittent (20 of ~98 runs, collection-order
dependent). Fixed in **#1958** with relative imports and an absolute fallback.

## Defect 2 — the same insert polluted the session

After #1958 the suite went from one collection error to **four**:

```
ImportError: cannot import name 'DATA_DIR' from 'config' (.../scripts/config.py)
  test_ml_feature_contract.py, test_regime_gate.py (FOREX_SYMBOLS/BOND_SYMBOLS in the other two)
```

`scripts/utils.py:19` did `sys.path.insert(0, <scripts dir>)` **unconditionally**, so importing it put `scripts/` at
`sys.path[0]` for the rest of the interpreter. `alpha_engine/*.py` do `from config import DATA_DIR` expecting
`alpha_engine/config.py` and got `scripts/config.py` — a different module, API keys, no `DATA_DIR`. A path insert is a
process-global side effect triggered by an import. Fixed in **#1961**: insert only when `__package__` is unset (direct
execution), relative import otherwise; `hmm_regime` also drops its now-redundant insert.

## Verified on main

Dispatch **`48513913741`**: `test (3.11): success`, `test (3.12): success`.

Local probes reproduced each stage before pushing:

| state | `sys.path[0]` | `import config` → |
|---|---|---|
| pristine `origin/main` | — | `ImportError: cannot import name 'post_to_api' from 'utils'` |
| after #1958 only | `scripts` | `scripts/config.py` (hence four new errors) |
| after #1961 | `<repo root>` | `alpha_engine/config.py`, `DATA_DIR ok`, `FOREX_SYMBOLS n=21` |

`python scripts/utils.py` still exits 0 on the absolute-import branch, so direct execution is unchanged.

## Why this mattered for the corpus

A collection error aborts the entire gate, so every one of those 20 failures meant **none** of the 747 tests ran — the
gate that is supposed to catch regressions was itself the thing failing. The row is now `GREEN_VERIFIED` with the run id,
and the two defects are recorded separately because fixing only the first made the second visible.
