# Badge-evidence review — alpha-engine-daily-picks

- **Verdict:** PROVISIONAL_GREEN
- **Run:** 52397432316 (schedule, main) — conclusion success
- **Reviewed:** 2026-12-28 by hermes-deepseek-flash (badge-only backlog batch)
- **Method:** run id resolved from this workflow's OWN runs endpoint; full run log downloaded and read; script text echoed into the log is rejected as evidence, only timestamped runtime output is quoted.

## Verbatim runtime evidence

```
2026-12-28T22:24:38.4765044Z Deployed to: https://findtorontoevents.ca/findstocks/alpha/
2026-12-28T22:24:29.9456022Z ##[warning]Proof-protocol metadata incomplete — candidates not money-ready
```

## Cause / finding

Deploy verified (Upload complete, then Deployed to the live URL). But all 19 generated picks were missing the proof-protocol keys pf, sharpe, n, wr, oos_pf and the gate only warns (exit 0): the run is green while the picks are not money-ready. Held at PROVISIONAL_GREEN for that reason.

## What the next run must show

latest_picks.json entries should carry pf/sharpe/n/wr/oos_pf (or the gate should fail the step) before this can be GREEN_VERIFIED.
