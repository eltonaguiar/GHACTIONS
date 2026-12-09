# Review stub — `master-automation-scheduler.yml`

| field | value |
|---|---|
| workflow | `master-automation-scheduler.yml` (Master Automation Scheduler) |
| trigger | `schedule` (4 crons: hourly :11, 4-hourly :11, daily 43 3, weekly 47 0) + `workflow_dispatch` |
| runs (sweep) | 249 |
| FAIL signatures | module_not_found:25, failed_step:1 |

## Run evidence
- Current schedule runs are **green** (last 20 schedule runs all `success`, e.g. 48270134384 @ 2026-12-09). No schedule failures in the last 100 runs.
- Historical documented failures:
  - **Run 47764890031** (2026-12-07 06:34Z, job `hourly-tasks`, conclusion `success` BUT broken): log shows a real traceback:
    ```
    File "signal_aggregator/picks_router.py", line 17, in <module>
        import requests
    ModuleNotFoundError: No module named 'requests'
    Error in aggregation: No module named 'requests'
    ```
    (source: `2026-12-07-gha-runtime-qa-batch2.md` §1). The aggregation block wrapped everything in `try/except`, printed the error, and exited 0 → hourly aggregation silently never ran. This is the `module_not_found:25` signature.
  - **Run 47770730498** (2026-12-07 07:19Z, job `hourly-tasks`, conclusion **failure**): commit step reddened *after a successful push* — the retry wrapper never checked `safe_push.sh`'s exit code (all 3 attempts ran, then `exit 1` unconditionally). This is the `failed_step:1` signature.

## YAML facts
- Per-job timeouts: hourly-tasks 30m, four-hourly-tasks 30m, daily-tasks 30m, weekly-tasks 360m.
- **No** `actions/cache`; `setup-python` has no `cache:`.
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: false`.
- `permissions: contents: write`.
- Current YAML already carries the fixes: hourly install now includes `requests` (`pip install aiohttp aiofiles numpy pandas schedule scikit-learn joblib requests`), the aggregation `except` now calls `sys.exit(1)`, and the commit retry loop now uses `if bash .github/scripts/safe_push.sh; then exit 0; fi`.

## Root cause
- **Missing dependency** (`requests`) in the hourly install step → `ModuleNotFoundError` inside a swallowed `except` → hourly aggregation no-opped green. (25 occurrences across runs.)
- **Push-loop control bug**: retry wrapper always ran 3 attempts and always `exit 1`, so a successful push reddened the job.

## Draft fix (exact changes)
- Both root causes are **already fixed in the current YAML** (requests added; `sys.exit(1)`; `if ... safe_push.sh; then exit 0; fi`). Verification run 47782119392 shows `Pushed successfully on attempt 1` → success.
- Remaining recommendation: **add `cache: 'pip'`** to the `setup-python` steps (hourly/daily/weekly) to cut repeated multi-package installs, and monitor the next 2–3 daily runs to confirm the module-not-found and push-loop fixes hold.

Disposition: **keep/fix — already remediated in tree; no further code change needed now**. Evidence-based; no invented signatures.
