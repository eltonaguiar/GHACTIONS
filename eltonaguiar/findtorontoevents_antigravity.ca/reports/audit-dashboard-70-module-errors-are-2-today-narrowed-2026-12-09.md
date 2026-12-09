# audit-dashboard: the 70× module_not_found is 2 today, and one is narrowed to a line — 2026-12-09 (wakeup 60)

## The count from the review was historical
`audit-dashboard`'s review reports `module_not_found x70`. Measured on its last **successful** run
(`48197484764`, 2026-12-09T00:36Z, head `9107cf30`), there are **2** occurrences and **2** distinct modules:

```
2026-12-09T00:48:41Z [WARNING] combined_confidence: DXY regime fetch failed (No module named 'yfinance') — gate disabled
2026-12-09T01:21:32Z [gatekeeper] ab_router import failed — A/B disabled: ModuleNotFoundError("No module named 'ml_gatekeeper'")
```

Both are *gates silently disabled on a green run* — the class the corpus exists to catch, but at 2 occurrences,
not 70.

## `ml_gatekeeper`, narrowed
The import is at `ml_gatekeeper/gatekeeper.py`:

```python
try:
    from ml_gatekeeper.ab_router import ABRouter, AB_ENABLED
except Exception as _ab_imp_err:
    print(f"[gatekeeper] ab_router import failed — A/B disabled: {_ab_imp_err!r}")
```

The message names **`ml_gatekeeper`**, the parent package — not `ab_router`. So the repo root was not on
`sys.path` at that moment.

## What the current workflow says, and why it is not conclusive
`audit-dashboard.yml` sets it **workflow-wide**:

```yaml
env:
  PYTHONPATH: ${{ github.workspace }}
```

at indentation 2, above `jobs:`. That applies to every step. Yet the step that fails ran at 01:21Z on a commit
from before it… or the import fails for a reason env cannot fix. I could not settle which from the log alone:
the step's printed environment is truncated in the excerpt I pulled.

`ml_gatekeeper/ab_router.py`'s existence was not checked either, which is the other way this can read
`No module named 'ml_gatekeeper'` in some interpreters.

## The decisive check, and it is already running
Run **`48236155786`** (head `e8419d1b`, the validation for the payload fix) is in flight. Its step log for
`Run ML Gatekeeper (pick quality scoring)` will show either the same line (still broken) or its absence
(fixed). That is one log read, not an inference.

## What I am not doing
Not editing `audit-dashboard.yml` on a partial mechanism. Adding a second `PYTHONPATH` where one already
exists workflow-wide would be a no-op if the cause is elsewhere, and this workflow is the single most
expensive one in the repo (80.7 min median) — a speculative change costs ~80 minutes per validation attempt.
