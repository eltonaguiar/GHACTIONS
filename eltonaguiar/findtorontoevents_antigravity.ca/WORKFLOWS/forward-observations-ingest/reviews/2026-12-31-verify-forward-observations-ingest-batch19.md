# Verify forward-observations-ingest - 2026-12-31 (badge backlog, batch 19)

- Run: 53065271023 (schedule, main, success, created 2027-01-01T00:53:49Z)
- Verdict: **PROVISIONAL_GREEN**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
refresh: {"ok": true, "rows_built": 4527, "took_ms": 84, "days": 0, "cache": "written", "generated_at": "2027-01-01T00:54:45+00:00"}
read endpoint ping: HTTP 200
after: {"ok": true, "cache": "present", "age_s": 0, "rows_cached": 4527, "generated_at": "2027-01-01T00:54:45+00:00", "build_ms": 84, "days": 0}
```

## Mechanism

Read endpoint deployed and answered HTTP 200 with a live DB ping; credential paths answered 403 (not served); cohort cache refreshed from 4527 stale rows to a fresh 4527-row cache (age_s 0). This newest run is green, but the two runs before it (53019150495, 52966747411) both concluded failure, so the workflow flaps.

## Caveat

Verdict is on the newest run only; the prior two failures are unexplained in this review.

## Next run must show

Two consecutive green runs with the same cache-refresh JSON, so the flap is resolved rather than sampled.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
