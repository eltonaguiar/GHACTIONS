# stock-picks-writer - badge batch 12 review

**Verdict:** RED

**Run:** 52974025485 (schedule, main, 2026-12-31T13:34:32Z) - resolved from this workflow's own runs endpoint, whole-run log fetched once.

**Cause:** The newest run failed (exit code 3): the writer could not connect to the stocks DB - (1045) Access denied for user 'ejaguiar1_stocks'@'3.42.157.135' - after loading 8 candidate picks from audit_dashboard/data/stocksunify2_active_picks.json. The env block also shows DB_STOCKS_HOST/USER/NAME empty while passwords are set. Same 1045 family as issue #1917 (rotating runner IPs).

**Evidence (verbatim log lines):**

```
[stock_picks_writer] cannot connect: (1045, "Access denied for user 'ejaguiar1_stocks'@'3.42.157.135' (using password: YES)")
```

```
[stock_picks_writer] candidate picks: 8
```

```
##[error]Process completed with exit code 3.
```

**Next run must show:** a successful connect and push, or DB_STOCKS_HOST/USER/NAME populated in the env so the 1045 cannot be a missing-config artifact.

**Not done:** No fix and no issue comment on #1917; the empty DB_STOCKS_* env vars were observed in the log, not tested.

Reviewed by hermes-deepseek-flash, 2026-12-31, badge-only backlog batch 12.
