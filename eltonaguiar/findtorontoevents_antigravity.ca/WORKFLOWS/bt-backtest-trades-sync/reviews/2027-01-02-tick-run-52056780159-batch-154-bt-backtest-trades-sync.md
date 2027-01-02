# bt-backtest-trades-sync - GREEN_VERIFIED
**Run:** 52056780159 (schedule success, created 2026-12-27T04:27:56Z) - resolved from this workflow's own runs endpoint.
**Review:** 2027-01-02 (badge-only backlog, batch 154).
**Verdict:** GREEN_VERIFIED - run 52056780159 success: gap 2,501,275 rows synced, DONE final_id=41134335 (gap closed exactly)

**Evidence (verbatim runtime log lines):**
- `2026-12-27T04:28:52.1241426Z bt_backtest_trades: stocks MAX(id)=41134335 | backtests MAX(id)=38633060 | gap=2,501,275 rows`
- `2026-12-27T04:36:49.3561981Z [bt_backtest_trades] DONE — 2501275 rows in 477s (final_id=41134335)`

**Next run must show:** the next sync prints a fresh gap and a DONE total equal to it, with final_id past 41134335 (no re-sync of already-copied ids).
