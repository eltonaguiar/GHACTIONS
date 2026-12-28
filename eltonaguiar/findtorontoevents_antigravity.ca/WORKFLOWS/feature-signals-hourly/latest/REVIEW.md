# Run evidence re-check - feature-signals-hourly - run 52257340569

- Verdict: **GREEN_VERIFIED**
- Run: `52257340569` (main) resolved from this workflow's own `/actions/workflows/<file>/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T08:33:30.5180963Z   [INFO] premiumIndex fallback: OKX https://www.okx.com (558 rows, attributed as okx_swap)
2026-12-28T08:33:30.5181893Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/feature_signals_latest.json picks=26
2026-12-28T08:33:31.0327018Z [main 28d88117] chore(audit): refresh feature_signals [skip ci]
2026-12-28T08:33:31.0327510Z  1 file changed, 135 insertions(+), 167 deletions(-)
2026-12-28T08:33:38.4073363Z Pushed successfully on attempt 1
```

- Note: 26 picks written to audit_dashboard/data/feature_signals_latest.json and alpha_engine/data/feature_signals.json, committed and pushed (1 file, 135+/167-). Bybit returned HTTP 403 for both hosts; the premiumIndex fallback to OKX covered it (558 rows, attributed as okx_swap).
- Next run must show: next run writes picks>0 and pushes; the Bybit 403 should stay a fallback path, not an empty signal set

- reviewer: hermes-deepseek-flash / badge batch 103 2026-12-28T12:05Z
