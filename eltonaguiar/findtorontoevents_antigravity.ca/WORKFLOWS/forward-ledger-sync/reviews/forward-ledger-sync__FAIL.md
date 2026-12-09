# Review stub — forward-ledger-sync.yml (FAIL)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow: `forward-ledger-sync.yml`
- Review date: 2026-12-09
- Sweep signature (Q4): 14 runs, `module_not_found:1`

## Run evidence (id / conclusion / date)

| Run id | Conclusion | Trigger | Date (UTC) | Failing step |
|---|---|---|---|---|
| 47614125694 | **failure** | schedule | 2026-12-06 06:31 | `Fetch live dashboard payload` + `Sync closed picks` |
| 47633329442 | **failure** | workflow_dispatch | 2026-12-06 09:28 | `Sync closed picks into the ledger` |
| 48266149827 | failure | push | 2026-12-09 08:59 | **0 jobs** (phantom run) |

## Error snippet (run 47614125694 log)

```
raise SystemExit("::error::payload has 0 recent_closed rows — refusing to sync from a broken payload")
...
Traceback (most recent call last):
ModuleNotFoundError: No module named 'pandas'
##[error]Process completed with exit code 1.
```

Run 47633329442 (workflow_dispatch) additionally shows:

```
raise SystemExit("::error::payload has 0 recent_closed rows — refusing to sync from a broken payload")
...
Traceback (most recent call last):
AttributeError: module 'forward_tracker' has no attribute 'load_plan'
##[error]Process completed with exit code 1.
```

## YAML facts

- Trigger: `schedule` cron `37 5 * * *` (05:37 UTC) + `workflow_dispatch` with `dry_run` input.
- `permissions: contents: write`.
- Concurrency: group `forward-ledger-sync`, `cancel-in-progress: false`.
- `timeout-minutes: 15`.
- Steps fetch live dashboard payload to `/tmp`, refresh benchmark closes, run
  `tools/forward_tracker.py sync`, build clock panel, then commit ledger.
- `tools/forward_tracker.py` imports `pandas` at module scope.

## Root cause (diagnosis)

1. **`module_not_found` (primary):** `tools/forward_tracker.py` imports `pandas`
   at module scope, but the job only installed `requests` in the `Refresh benchmark closes`
   step. On run 47614125694 the `Sync closed picks` step died with
   `ModuleNotFoundError: No module named 'pandas'`.
2. **Broken upstream payload:** the live dashboard payload had `0 recent_closed rows`;
   the fetch step raises `SystemExit` and refuses to sync. This is a *guard*, but it
   fails the run whenever the upstream `dashboard_data.json` is empty/stale.
3. **Code drift:** run 47633329442 hit `AttributeError: module 'forward_tracker' has
   no attribute 'load_plan'` — the CLI/API surface changed without updating the call site.

## Draft fix

- Install `pandas` (+ `requests`) in the job before invoking `forward_tracker.py`
  (the `Sync closed picks` step), not only in the benchmark step. Consider a single
  `pip install -r` at job start.
- Update the `forward_tracker.load_plan` call site to the current API/canonical symbol.
- Treat the "0 recent_closed rows" case as a **warning + skip-commit** instead of a
  hard `SystemExit` failure unless the payload is missing entirely, so a momentarily
  empty upstream doesn't produce a red scheduled run.
- `workflow_dispatch` dry_run path already exists; route the payload-fetch guard
  through it so the run can self-heal without failing.
