# Verify mysql-trading-sync - 2026-12-31 (badge backlog, batch 19)

- Run: 53079118078 (schedule, main, success, created 2027-01-01T02:58:24Z)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
[OK]  Sync complete: 4239 upserted, 7383 dedup skipped, 0 errors
[OK]  pnl_pct verify: checked=9782 ok=9471 mismatch=311 skipped_no_inputs=1689 filled_at_close=298 fill_skipped_guard=13 (tolerance=0.01 pp; mismatches were dropped to NULL)
[OK]  DB totals: 174639 picks (0 active)
```

## Mechanism

Full sync to mysql.50webs.com completed with 0 errors; 4239 rows upserted, 311 rows whose upstream pnl_pct disagreed with compute_pnl were dropped to NULL rather than shipped, and the post-sync status standardisation found 0 non-canonical rows.

## Caveat

311 mismatched pnl values is a data-quality signal in the upstream producers, not in this sync; 'DB totals: 0 active' while 1993 OPEN rows exist per the status distribution is worth a follow-up.

## Next run must show

The same three [OK] lines with mismatch trending down (upstream pnl_pct writers corrected).

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
