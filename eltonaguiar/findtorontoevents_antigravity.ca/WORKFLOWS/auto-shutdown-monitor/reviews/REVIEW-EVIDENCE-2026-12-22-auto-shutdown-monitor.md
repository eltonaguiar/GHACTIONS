# auto-shutdown-monitor — re-evidence 2026-12-22 (RED held)

**Verdict: RED**

**Run:** 51008803307 (event: schedule, attempt 3, run_number 234, created 2026-12-22T08:17:04Z, completed 2026-12-22T08:54:26Z, conclusion: failure, head `ea761e6a67`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 11:26 EST (2026-12-22T11:26:00Z)

## Prior record

meta.json last_completed_run was run 49243912867 (2026-12-14): 40 sources, 31 problems, 23 HARD_STOP, 4 DEMOTE_TO_PAPER, failed with `##[error]HARD_STOP sources detected`.

## Cited log lines (run 51008803307)

```
monitor	UNKNOWN STEP	2026-12-22T08:54:24.4737850Z Auto-Shutdown Monitor — 47 sources checked
monitor	UNKNOWN STEP	2026-12-22T08:54:24.4738313Z Problems: 37
monitor	UNKNOWN STEP	2026-12-22T08:54:24.4757763Z   🔴 etf_scanner                         n=  30 WR=3% last10_WR=0% Sharpe=-3.57 [HARD_STOP] | drawdown=240% of cumulative profits>20%
monitor	UNKNOWN STEP	2026-12-22T08:54:24.4899894Z ##[error]HARD_STOP sources detected - review the monitor output above
monitor	UNKNOWN STEP	2026-12-22T08:54:24.4908900Z ##[error]Process completed with exit code 1.
backfill-pnl	UNKNOWN STEP	2026-12-22T08:18:21.8188862Z Found 413 rows with NULL pnl_pct and valid entry/exit prices
backfill-pnl	UNKNOWN STEP	2026-12-22T08:18:21.8189930Z Fixed: 331 rows | Skipped (no valid prices): 54 | Sign violations: 28
backfill-pnl	UNKNOWN STEP	2026-12-22T08:18:22.4097693Z closed_at backfill: 403 rows
```

## Counts in the monitor report

- HARD_STOP: 28
- DEMOTE_TO_PAPER: 4
- OK: 10
- NO_DATA: 5
- Total: 47 sources, Problems: 37

Delta vs 2026-12-14: +7 sources, +6 problems, +5 HARD_STOP. Consecutive failing main runs: 50464109451 (12-19), 50600703203 (12-20), 50759094361 (12-21), 51008803307 (12-22).

## Second job (backfill-pnl) succeeded

`Found 413 rows with NULL pnl_pct and valid entry/exit prices`
`Fixed: 331 rows | Skipped (no valid prices): 54 | Sign violations: 28`
`closed_at backfill: 403 rows`

## Whole-log scan

`gh run view 51008803307 --log` = 722 lines. Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error`: 3 lines — the two `##[error]` lines above and the echoed `echo "::error title=auto-shutdown-monitor::tools/backfill_null_pnl.py failed - see traceback above"` script line (line 651), not executed.

## Method

Run id from `/actions/workflows/auto-shutdown-monitor.yml/runs?branch=main`; every cited line is an exact substring of `gh run view 51008803307 --log`; counts computed from the `n=` status lines in the log; stored workflow.yml refreshed from origin/main.
