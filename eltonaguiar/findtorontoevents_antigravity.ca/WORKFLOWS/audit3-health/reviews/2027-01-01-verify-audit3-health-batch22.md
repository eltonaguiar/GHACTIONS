# Verify audit3-health - 2027-01-01 (badge backlog, batch 22)

- Run: 53172691458 (newest run of this workflow, created 2027-01-01T17:23:13Z)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T17:23:57.7898834Z denylist healthy: armed, recent, and carrying kills
2027-01-01T17:23:57.8322988Z ledger generated_at=2027-01-01T12:34:28.429491+00:00 classes=7 coverage_mode=canonical scored=8912
2027-01-01T17:23:57.8323482Z verdicts: {'n_proven': 0, 'n_candidate': 0, 'n_weak': 44, 'n_kill': 6}
2027-01-01T17:23:58.1277566Z denial rows: 7579 | first 2026-11-19T21:04:52Z | last 2027-01-01T15:09:23Z
```

## Mechanism

The health gate checked the denylist, the ledger freshness (4.8h) and coverage mode, then printed the forward-ledger and denylist-hit summaries.

## Caveat

- The health gate passes, but the ledger carries 0 proven and 0 candidate verdicts against 44 weak and 6 kill rows - green here means the ledger is fresh and armed, not that strategies are healthy.

## Next run must show

At least one non-zero n_proven or n_candidate verdict, or an explicit statement that the book genuinely has none.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
