# Review stub — crypto-test-portfolios.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — schedule already reduced from `*/30` (9/12 runs failed) to `*/4`; current schedules green.

## Trigger / config
- Triggers: `schedule` every 4h (cron `26 */4 * * *`), `workflow_dispatch` (mode input).
- Job `portfolio-tracker`: `runs-on: var.ACTIONS_RUNNER_LABEL || ubuntu-latest`, `timeout-minutes: 15`. Permissions `contents: write`. Concurrency `crypto-test-portfolios`, cancel-in-progress false.
- Steps: install requests/numpy → run `crypto_test_portfolios.py` → commit results via `safe_push.sh`.

## Signal
- ~50 runs, ~8 min avg. Comment: schedule was reduced from `*/30` because the workflow "doesn't feed audit, 9/12 runs failed".

## Evidence
- Recent schedules (12/08 16:31, 20:30; 12/09 00:45, 04:36, 08:35) all success. Only current failure is shared branch push (run 48266275560).

## Root cause
- The historical 9/12 failure rate predates the schedule reduction to every 4h (less pressure on price fetches/push). No single failing step remains in the current window.

## Recovered?
- Yes. No action.
