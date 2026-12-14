# auto-shutdown-monitor — RED

**Verdict: RED** (workflow gate is correct; the defect is the strategy data it reports)

- **Latest run:** `49243912867` (schedule, main, 2026-12-14T08:25:03Z) — **failure**
- **Previous run:** `49086571626` (schedule, 2026-12-13T08:21:03Z, attempt 3) — failure
- **Reviewer:** hermes-cron-fleet-review (fleet review routine), 2026-12-14T08:45Z

## Cited log lines (run 49243912867)

```
2026-12-14T08:36:55.2150049Z Auto-Shutdown Monitor — 40 sources checked
2026-12-14T08:36:55.2150571Z Problems: 31
2026-12-14T08:36:55.2151348Z   🔴 alpha_engine_fast                   n= 100 WR=33% last10_WR=50% Sharpe=-4.17 [HARD_STOP] | drawdown=50338% of cumulative profits>20%
2026-12-14T08:36:55.2159537Z   🔴 etf_scanner                         n=  26 WR=4% last10_WR=0% Sharpe=inf [HARD_STOP] | drawdown=215% of cumulative profits>20%
2026-12-14T08:36:55.2167509Z   🔴 quan_engine                         n=  18 WR=50% last10_WR=70% Sharpe=inf [HARD_STOP] | drawdown=329% of cumulative profits>20%
2026-12-14T08:36:55.2273208Z ##[error]HARD_STOP sources detected - review the monitor output above
2026-12-14T08:36:55.2297071Z ##[error]Process completed with exit code 1.
```

## What changed since the 2026-12-13 run

| metric | 2026-12-13 | 2026-12-14 |
|---|---|---|
| sources checked | 39 | 40 |
| problems | 30 | 31 |
| HARD_STOP | 22 | **23** |
| DEMOTE_TO_PAPER | 4 | 4 |
| NO_DATA | 4 | 4 |

- **New HARD_STOP:** `etf_scanner` (n=26, WR=4%, last10_WR=0%, drawdown 215% of cumulative profits).
- **Cleared:** none.
- **Second consecutive red.** Not intermittent: the gate is doing exactly what the comment promised after #2199 made it reachable.

## What this establishes

The workflow is healthy. The open defect is the strategy layer: **23 strategies are past hard-stop
thresholds** and 4 more are marked DEMOTE_TO_PAPER. Needs a strategy/portfolio decision (stop or
demote), not a workflow edit. Until that happens this row stays RED by construction.

## Next run must show

Either the HARD_STOP set shrinking (strategies stopped/demoted) or `Problems: 0`; a green run with
`Problems: >=1` would mean the gate regressed to warn-only.
