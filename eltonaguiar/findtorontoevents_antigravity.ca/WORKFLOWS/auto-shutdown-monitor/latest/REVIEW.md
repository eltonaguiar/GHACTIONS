# auto-shutdown-monitor — RED (re-evidenced 2026-12-22)

**Verdict: RED**

**Run:** 51008803307 (schedule, created 2026-12-22T08:17:04Z, completed 2026-12-22T08:54:26Z, conclusion failure, head `ea761e6a67`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T11:26:00Z

## Cited log lines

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

## What this establishes

The monitor checked 47 sources, flagged 37 problems (28 HARD_STOP, 4 DEMOTE_TO_PAPER, 10 OK, 5 NO_DATA) and failed with `##[error]HARD_STOP sources detected`; the prior record (2026-12-14, run 49243912867) had 40 sources / 31 problems / 23 HARD_STOP, so the failure set is growing.
The separate backfill-pnl job succeeded (331 rows fixed, 403 closed_at backfilled). Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-auto-shutdown-monitor.md`.
