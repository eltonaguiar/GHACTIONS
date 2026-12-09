# Review stub — penny-stock-picks.yml

**Status:** SUSPECT — reviewed. **Verdict:** No open failure; healthy.

## Trigger / config
- Triggers: `schedule` weekdays 12:09 UTC, `workflow_dispatch`.
- Jobs:
  - `penny-picks`: `runs-on: var.ACTIONS_RUNNER_LABEL || ubuntu-latest`, `timeout-minutes: 45`; install yfinance/requests/numpy/pandas/scipy; run `penny_stock_picks.py`; commit report via safe_push.
  - `track-picks` (needs penny-picks): 15m; tracks active picks with yfinance; all API/track calls wrapped in try/except with graceful `exit(0)` on transient errors.
- Permissions `contents: write`. Concurrency per-ref, cancel-in-progress false.

## Signal
- ~6 runs, ~7.2 min avg.

## Evidence
- Recent schedules (12/02–12/08) all success. No failing step in current window (no fail_all entry for the fix-branch set beyond the shared dependency failure).

## Root cause
- No recurring failure identified. The tracking job is explicitly best-effort (won't fail on API/JSON issues).

## Recovered?
- Yes. No action.
