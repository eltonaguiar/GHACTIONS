# Review stub — forward-signal-scanner.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — missing `scipy` dependency was the historical failure; added to install; current schedules green.

## Trigger / config
- Triggers: `schedule` every 2h (cron `44 */2 * * *`), `workflow_dispatch`.
- Job `scan`: `runs-on: var.ACTIONS_RUNNER_LABEL || ubuntu-latest`, `timeout-minutes: 30`, job-level `permissions: contents: write`. Concurrency per-ref, cancel-in-progress false.
- Steps: install **requests/numpy/pandas/scipy** → run `incubator/backtest_team/forward_signal_scanner.py --full` → Discord freshpicks (`|| skipped`) → commit via safe_push 3× retry.

## Signal
- ~98 runs, ~6.3 min avg.

## Evidence
- Recent schedules (12/08–12/09) all success. Earlier failure (run 45764903476, 11/26, dispatch head verify/self-hosted-routing) failed with `python: can't open file '…/forward_signal_scanner.py': [Errno 2] No such file or directory` — a **branch-specific path/checkout** issue on a verify branch, not a schedule issue.
- YAML comment documents prior missing-module failure (run 47768223144): `[ERROR] Loading UltimateOmniscientStrategy: No module named 'scipy'` — fixed by adding `scipy` to the install line.

## Root cause
- Historical: missing `scipy` for the strategy loader (fixed). The 11/26 dispatch failure was a path-availability issue on the verification branch, not the scheduler.

## Recovered?
- Yes. No action.
