# Verify audit3-evidence - 2027-01-01 (badge backlog, batch 22)

- Run: 52233859966 (newest run of this workflow, created 2026-12-28T05:44:04Z)
- Verdict: **GREEN_VERIFIED (caveat)**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2026-12-28T05:44:55.4229858Z wrote audit_dashboard/data/audit3_evidence.json: 4658 records, 480 strategies, 111 class mismatches, db=up
2026-12-28T05:45:04.2107978Z Pushed f36d79f90 on index-only attempt 1
2026-12-28T05:45:04.7983378Z uploaded audit_dashboard/audit3.html -> /findtorontoevents.ca/audit3/index.html
```

## Mechanism

The weekly evidence job reconciled the audit3 ledger against the backtest DBs (db up), wrote 4658 records, committed index-only and FTP-uploaded the audit3 page.

## Caveat

- This is the newest run because the workflow is WEEKLY (`cron: '41 5 * * 1'`); the run is from 2026-12-28, so the evidence is 4 days old by construction.
- The run reports `111 class mismatches` between the evidence ledger and the DB rows it read; db connectivity was up.

## Next run must show

Next Monday's run with the class-mismatch count trending down (111 this run).

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
