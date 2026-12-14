# badge-only T179 — edge-decay-check

- workflow file: `.github/workflows/edge-decay-check.yml` (id 282205671)
- run: 49235369844 (schedule), created 2026-12-14T07:27:35Z
- verdict: **SILENT_FAILURE**

```
2026-12-14T07:28:43.9980977Z   UNTIERED   {'status': 'CRITICAL', 'recent_wr': 0.4033, 'baseline_wr': 0.1899, 'decay_pp': -21.34, 'recent_n': 538, 'baseline_n': 1053, 'as_of_utc': '2026-12-14T07:28:43.923160Z'}  <-- CRITICAL
```

Green while UNTIERED CRITICAL; schedule never passes --fail-on-alert and main() only fails on S/A/B (tools/edge_decay_monitor.py:200-208), so it can never fail. Committed audit_trail/data/edge_decay_report.json is the 2026-04-09 snapshot (as_of_utc 2026-04-09T00:34:05Z, recent_wr 0.3132); workflow only uploads the artifact. Issue #2293.
