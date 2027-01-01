# Verify bt-backtest-trades-sync - 2026-12-31 (badge-only backlog, batch 18)

- Run: 52056780159 (schedule, main, success, created 2026-12-27T04:27:56Z)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
2026-12-27T04:28:52.1241426Z bt_backtest_trades: stocks MAX(id)=41134335 | backtests MAX(id)=38633060 | gap=2,501,275 rows
2026-12-27T04:36:49.3561981Z [bt_backtest_trades] DONE — 2501275 rows in 477s (final_id=41134335)
```

## Mechanism

The resume sync read the id gap between the stocks and backtests replicas (2,501,275 rows) and then copied exactly 2,501,275 rows at ~5.2k rows/s, ending at final_id=41134335 = the source MAX(id). The numbers reconcile, so this is a real completed sync, not a badge. Caveat: this is the newest run of the workflow (5 days old at review time) - nothing has run since 2026-12-27, so the schedule may be paused. The step that notifies the COMS gateway curls 192.168.2.32:8788, times out after 132s and is swallowed by `|| echo` (declared expected on cloud runners) - wasted minutes, not a failure.

## Next run must show

a fresh run with a DONE line whose final_id equals the then-current stocks MAX(id), and gap == rows synced

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
