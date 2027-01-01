# Verify audit-dashboard - 2027-01-01 (badge backlog, batch 22)

- Run: 53164518959 (newest run of this workflow, created 2027-01-01T16:16:03Z)
- Verdict: **GREEN_VERIFIED (caveat)**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T17:18:00.7081290Z FTP deploy: 3/3 targets OK — every surface serves this run's payload
2027-01-01T17:14:14.0350589Z Pushed successfully on attempt 2
2027-01-01T16:58:36.7942414Z ##[warning]db_health_check failed (non-fatal by design)
2027-01-01T16:58:38.7032100Z ##[warning]one or more asset classes FAILED the promotion gate — see /audit/validation_gate.html (finding, not a pipeline error)
```

## Mechanism

The hourly audit pipeline regenerated the dashboard payload, committed and pushed it (first push rejected, retry succeeded), and FTP-deployed 3/3 targets, each confirmed to serve this run's payload.

## Caveat

- FTP deploy reported 3/3 targets OK, but the run also logged `##[warning]db_health_check failed (non-fatal by design)`, a promotion-gate failure for at least one asset class (a finding, not a pipeline error) and an `after_cost_net_per_trade is null on every row` warning.
- The commit push was rejected once (`! [rejected] HEAD -> main (fetch first)`); the terminal state is the successful retry (`Pushed successfully on attempt 2`), so the verdict rests on the retry line, not on the first attempt.

## Next run must show

The same 3/3 FTP deploy line with `db_health_check` warning cleared or explained, and no rejected push.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
