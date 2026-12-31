# Badge batch 6 - pick-funnel-nightly - 2026-12-31

- **Verdict:** SILENT_FAILURE
- **Run:** 52902956117 (newest on main; conclusion success, created 2026-12-31T04:40:22Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow pick-funnel-nightly.yml --branch main`; log read with `gh run view 52902956117 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-31T04:41:09.3809109Z [build_recency_summary] DB unreachable ((1045, "Access denied for user '***_stocks'@'20.9.244.87' (using password: YES)")); falling back to dashboard JSON
2026-12-31T04:41:09.4169956Z FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/dashboard_data.json'
2026-12-31T04:41:09.4977324Z FileNotFoundError: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/pick_funnel_90d.json'
2026-12-31T04:41:20.0345111Z Pushed successfully on attempt 1
2026-12-31T04:41:42.1667326Z   SKIP  [pick_funnel   ] /findtorontoevents.ca/audit/data/pick_funnel_today.json  (local missing — not built on this runner)
```

## Mechanism

Green run, but the recency summary never built: MySQL 1045, then the dashboard-JSON fallback itself was missing, then pick_funnel_90d.json was missing, and the tracebacks were swallowed. The deploy still pushed pick_funnel.html and SKIPped pick_funnel_today.json / pick_funnel_90d.json / pick_funnel_rejected_universe.json as "local missing". The 2026-12-30 run 52680716315 shows none of these errors and deployed those files, so this is a new, badge-hidden data loss (same 1045 class as #1917).

## Next run must show

A run with no 1045/FileNotFoundError in build_recency_summary and no SKIP lines for pick_funnel_today.json.
