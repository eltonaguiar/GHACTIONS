# Review stub — `mysql-trading-sync.yml`

| field | value |
|---|---|
| workflow | `mysql-trading-sync.yml` (MySQL Trading Picks Sync) |
| trigger | `schedule` `54 * * * *` + `workflow_dispatch` |
| runs (sweep) | 191 |
| FAIL signatures | module_not_found:17 |

## Run evidence
- Current schedule runs are **green** (last 20 schedule runs all `success`, e.g. 48266125085 @ 2026-12-09). No schedule failures in the last 100 runs.
- Historical failure (documented in the workflow YAML comment, lines 47–51):
  - The `Sync trading picks to MySQL` step invoked `python alpha_engine.mysql_trading_sync` **by path**, and the script's top-level `from alpha_engine import config` (line 22) raised `ModuleNotFoundError` because the repo root was not on `sys.path` (the script's own `sys.path.insert` is at ~line 590, too late). Result: **all 3 retries failed every run (~66× failures)** → the `module_not_found:17` signature.

## YAML facts
- `timeout-minutes: 10` (job `sync`).
- `setup-python` has **`cache: 'pip'`** (the only one of the five reviewed workflows with a declared pip cache).
- Concurrency: group `mysql-trading-sync`, `cancel-in-progress: false`.
- `permissions: contents: read`.
- Retry loop: `for i in 1 2 3` invoking `python -m alpha_engine.mysql_trading_sync` (module form), sleeping `i*10`s; exits 1 after 3 failed attempts. Second step `Standardize legacy statuses` runs `if: always()` and is independent of the sync result.

## Root cause
- **Wrong invocation form** → `ModuleNotFoundError` on `alpha_engine` import, repeated on all retries every run. The fix (run as a module) is **already present** in the current YAML (`python -m alpha_engine.mysql_trading_sync`), so the module-not-found signature should no longer occur.

## Draft fix (exact changes)
- Already remediated in tree: switch to `python -m alpha_engine.mysql_trading_sync` (present). 
- Secondary (optional) hardening: the 10-min timeout with a 3×10s sleep frame is tight if the DB is slow; consider `timeout-minutes: 15`, and add a `::error::` annotation naming the actual `ModuleNotFoundError`/DB error text on final failure (currently only `"DB sync failed after 3 attempts"`) so a future recurrence is diagnosable. No cache/code bug to fix.

Disposition: **keep/fix — already remediated; monitor next runs**. Evidence-based; no invented signatures.
