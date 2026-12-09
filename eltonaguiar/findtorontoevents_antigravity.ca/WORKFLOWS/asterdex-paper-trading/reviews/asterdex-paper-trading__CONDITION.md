# Review — asterdex-paper-trading.yml (CONDITION)

- **Flagged:** CONDITION — 184 runs, timeout:27, mid cost
- **Reviewed:** 2026-12-09

## Run evidence
- Last 100 runs: 89 success / 10 skipped / 1 failure
- The 10 `skipped` are **by design**: a `trade` job guard skips the midnight `39 0 * * *` slot
  (daily-summary owns it) — this matches the intended two-cron schedule, not a failure.
- The 1 `failure` (48266205195) is a push-triggered artifact on
  `fix/ml-retrain-requirements-pin` (0 jobs).
- Recent hourly `trade` runs succeed in ~1–2 min.

## Signature
- `timeout:27` historical / not reproduced. The commit step uses a 3-attempt push loop with
  `git pull --rebase` + `safe_push.sh`; push contention historically manifested as timeouts and has
  been handled.

## YAML facts
- `on.schedule`: `12 * * * *` (hourly trade) + `39 0 * * *` (daily summary) + workflow_dispatch
- Concurrency: workflow group `cancel-in-progress: false`; job-level group
  `asterdex-paper-trading-${{ github.event_name }}`, `cancel-in-progress: false`
- `permissions: contents: write`; `trade` `timeout-minutes: 12`; `daily-summary` 30
- `trade` `if: github.event.schedule != '39 0 * * *'`; `daily-summary` `if: always()` + needs:trade
- Steps: strategy_runner → dashboard gen → commit (3-attempt loop) → lftp deploy → Discord summary

## Classification: **CLEAN**
Recent non-success runs are intentional skips (midnight slot) + push artifacts. No active timeout
issue; schedule runs green.

## Recommended hardening
- Keep `cancel-in-progress: false` (writer) — comment notes a cancelled run would lose output.
- The 3-attempt commit loop duplicates `safe_push.sh`; fine as-is.
