# Verify audit3-denylist-watchdog - 2027-01-01 (badge backlog, batch 22)

- Run: 53183200172 (newest run of this workflow, created 2027-01-01T18:49:20Z)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T18:50:05.5875363Z denylist healthy: armed, recent, and carrying kills
2027-01-01T18:50:05.5874957Z  "max_age_days_checked": 3.0
```

## Mechanism

The watchdog asserted the denylist ledger is armed, recent (3.0 days checked) and carrying kills, then exited green.

## Next run must show

The same `denylist healthy` line.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
