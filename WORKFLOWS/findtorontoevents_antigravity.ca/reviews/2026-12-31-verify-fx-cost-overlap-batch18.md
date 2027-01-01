# Verify fx-cost-overlap - 2026-12-31 (badge-only backlog, batch 18)

- Run: 52995606273 (schedule, main, success, created 2026-12-31T16:01:32Z)
- Verdict: **PROVISIONAL_GREEN**
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
2026-12-31T16:07:59.1831383Z === BLOCKED_NO_REPRESENTATIVE_SESSION (OFF_SESSION_OUTSIDE_OVERLAP) ===
2026-12-31T16:08:08.1321842Z Pushed successfully on attempt 1
```

## Mechanism

The run is green but measured nothing: the sampler refused because 16:07Z is outside the forex session overlap (OFF_SESSION_OUTSIDE_OVERLAP), so decision cost is None bp, and it committed the blocked artifacts and pushed. The workflow fires roughly every 10 minutes around the clock, so runs outside overlap are no-op commits of BLOCKED artifacts - a cost/noise defect; it should be scheduled inside the overlap only.

## Next run must show

a run inside the overlap that prints a numeric decision cost instead of BLOCKED_NO_REPRESENTATIVE_SESSION

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
