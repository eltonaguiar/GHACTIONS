# Badge-evidence review — audit-hourly-update

- **Verdict:** GREEN_VERIFIED
- **Run:** 52441933193 (schedule, main) — conclusion success
- **Reviewed:** 2026-12-28 by hermes-deepseek-flash (badge-only backlog batch)
- **Method:** run id resolved from this workflow's OWN runs endpoint; full run log downloaded and read; script text echoed into the log is rejected as evidence, only timestamped runtime output is quoted.

## Verbatim runtime evidence

```
2026-12-29T03:34:43.1636051Z {"last_run": "2026-12-29T03:34:43.021514+00:00"}
2026-12-29T03:34:43.8080411Z [main 86990353] audit: hourly update 2026-12-29 03:34 UTC [skip ci]
```

## Cause / finding

Staleness marker was written (the 'may have failed silently' warning is script text in the Run group and never executed) and the commit landed with 2 files changed.

## What the next run must show

the next hourly run should again write hourly_update_last_run.json and commit; no WARNING line in output.
