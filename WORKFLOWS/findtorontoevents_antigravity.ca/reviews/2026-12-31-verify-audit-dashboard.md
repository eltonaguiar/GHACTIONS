# Verify audit-dashboard - 2026-12-31 (badge-only backlog, this tick's unit)

- Run: 52930264229 (schedule, main, failure, created 2026-12-31T08:19:27Z, attempt 3)
- Verdict: **RED** (confirmed, unchanged)
- Evidence class: log-verified (quoted lines asserted as exact substrings of this run's ANSI-stripped log)

```log
2026-12-31T09:51:27.3596904Z ##[error]published payload generated_at 2026-12-30T21:04:23.971788+00:00 is 12.8h old > 5.0h threshold
2026-12-31T09:51:10.3501027Z ##[warning]Hyro sub-step(s) non-success: quan_bridge=skipped pick_perf=skipped ml_optimizer=skipped enhanced_scoring=skipped  — /audit Hyro JSON or ML rankings may be stale; see pipeline_health.json and step logs.
2026-12-31T09:51:36.7478410Z GitHub Pages:             404
```

## Mechanism

Genuine failure, not a badge artifact: the publish step refused because the published payload was 12.8h old against a 5h threshold, and the step exited 1 (run attempt 3). All four Hyro sub-steps were skipped, so the Hyro JSON / ML rankings leg produced nothing, and the live-URL check found GitHub Pages 404 (the project's own audit surfaces on findtorontoevents.ca returned 200). The previous completed run (2026-12-30T20:15Z) succeeded, so this is a regression in the last ~16h, and the run currently in progress is attempt 2 of the next tick.

## Next run must show

a completed run with the publish step green: a payload younger than 5h, Hyro sub-steps not all skipped, and no `##[error]` line. GitHub Pages 404 on this repo should be explained (expected if the site lives on 50webs) or fixed.
