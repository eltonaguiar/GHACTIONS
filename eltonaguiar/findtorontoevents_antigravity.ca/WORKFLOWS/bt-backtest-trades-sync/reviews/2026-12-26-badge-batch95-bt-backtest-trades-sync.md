# Review: bt-backtest-trades-sync

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 50580756621 · batch 95 (T400)
**Verdict: GREEN_VERIFIED**

## Evidence

```
[bt_backtest_trades] resume cutoff_id=36336832
[bt_backtest_trades] DONE — 2295998 rows in 525s (final_id=38632830)
curl: (28) Failed to connect to 192.168.2.32 port 8788 after 135864 ms: Could not connect to server
```

## What it did

Weekly cron (`24 4 * * 0`). Synced exactly the measured gap: 2,295,998 rows from the stocks DB into the backtests DB at ~4,370 rows/s, final_id 38632830, matching `gap=2,295,998 rows` printed at the start. Real DB side effect, no commit needed.

## Caveat

Two noisy non-fatal defects in the same run: the pip cache step failed (`tar: ../../../../.cache: Cannot mkdir: Permission denied`, then `Failed to save: Unable to reserve cache`), and a curl to 192.168.2.32:8788 hung 135 s before failing - neither is masked into the sync verdict, but both burn minutes.

## Next run must show

A run whose cache step does not error and whose post-sync curl does not hang 135 s.
