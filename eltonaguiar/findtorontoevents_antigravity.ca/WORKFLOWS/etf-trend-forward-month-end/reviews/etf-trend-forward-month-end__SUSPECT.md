# Review stub — etf-trend-forward-month-end.yml

**Status:** SUSPECT — reviewed. **Verdict:** Recovered — commit-step timeout was the root cause; replaced with `safe_commit_push.sh`; current schedules green.

## Trigger / config
- Triggers: `schedule` Tue–Sat 22:40 UTC (the tool self-gates to month-end), `workflow_dispatch`.
- Job `month-end`: `ubuntu-latest`, `timeout-minutes: 15`. Permissions `contents: write`. Concurrency `etf-trend-forward-month-end`, cancel-in-progress false.
- Steps: install yfinance/pandas → refresh frozen universe (append-only) → verify 20-ETF universe → ledger stats → record month-end → stats → **commit ledger record** (`safe_commit_push.sh`, MAX_TOTAL_SECONDS 480).

## Signal
- ~13 runs, ~7 min avg. 2 scheduled failures (12/02 & 12/03).

## Evidence
- **Failing step** (run 47220605224, 12/03): `Commit the ledger record` timed out after **8 minutes** — `##[error]The action 'Commit the ledger record' has timed out after 8 minutes.` (git-auto-commit-action, hot main). All preceding ledger steps succeeded.
- Next run (12/08) success after the YAML replaced `git-auto-commit-action` with the contention-aware `safe_commit_push.sh` (rebase + backoff, 480s budget).

## Root cause
- Commit timeout on hot main (heavy parallel auto-commit traffic). Root cause documented in-file; the fix (safe_commit_push.sh) is already present. High confidence — direct timeout traceback + comment.

## Recovered?
- Yes. No action. Watch the next month-end run (early January) to confirm under real month-end load.
