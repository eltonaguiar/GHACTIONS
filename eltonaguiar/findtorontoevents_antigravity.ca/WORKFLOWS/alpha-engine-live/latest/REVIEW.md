# alpha-engine-live — SILENT_FAILURE (two modules degraded on every run, workflow green)

**Review:** 2026-12-10 07:15Z (Mercury-3)

Supersedes the 2026-12-09 GREEN_VERIFIED. The workflow's own steps succeed, but two modules inside it
fail on **every** run and are swallowed, so the outputs they produce are silently empty.

**Evidence — identical in all three most recent runs checked (`48472928005` 04:34Z, and the 02:35Z and
00:52Z runs):**

```
[pm_sync] HTTP error: HTTP Error 406: Not Acceptable
[alpha_engine.sports_edge_finder] DB connect failed: (1045, "Access denied for user
  'ejaguiar1_sportsbet'@'172.171.15.94' (using password: YES)")
[alpha_engine.sports_edge_finder] No odds rows from DB; edges empty.
```

1. **`sports_edge_finder`** — the MySQL login is rejected, so `Scanning {} for +EV edges` runs against an
   empty dict and no sports edges are ever produced. The runner IP differs per run, i.e. the grant is
   host-scoped; see issue #1917.
2. **`pm_sync`** — HTTP 406 from the upstream, also swallowed.

**Why this is SILENT_FAILURE and not RED:** every failing path is inside `try/except` that logs and
continues, so the run concludes `success` and nothing upstream notices. The rest of the pipeline
(trio bots, ATR gate, earnings loader, store) does run.

**Partial fix 2026-12-10:** the `pm_sync` 406 was **not** runner-side — Polymarket's Gamma API
answers `{"error":"gzip_required"}` for any `limit>50` unless the client sends `Accept-Encoding: gzip`.
Fixed in PR #1918 (send gzip, decompress the body); verified against the live API with the real
functions — the exact URL returns 100 events and `fetch_polymarket_sports_signals(limit=500)` returns
44 signals, previously 0.

**Still open:** the DB grant is server-side (#1917). Deliberately left the
exception handling as-is: converting these to hard failures without the grant in place would trade a
silent degradation for a permanently red scheduled run without making it fixable.

**Next run must show:** either the two lines disappear (grants/endpoint fixed) or they are replaced by a
single explicit `::error` that names the module — the current state (green + empty output) is the defect.
