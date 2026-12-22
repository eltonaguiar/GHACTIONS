# backfill — RED (re-evidenced 2026-12-22)

**Verdict: RED**

**Run:** 51012682643 (schedule, created 2026-12-22T08:38:03Z, completed 2026-12-22T08:40:11Z, conclusion success, head `c20ebe1d5565`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T10:36:00Z

## Cited log lines

```
backfill	Run backfill for missing sources	2026-12-22T08:39:07.2781369Z === Backfilling 5 missing audit trail sources ===
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1915284Z --- Claude Gainer ML ---
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1915885Z   Inserted: 1
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1916242Z --- Super Signals ---
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1916741Z   Inserted: 19
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1920450Z --- Regime Terminal ---
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1920821Z   Inserted: 9
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1921154Z --- Genome DNA ---
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1921492Z   Inserted: 0
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1921786Z --- Predictions Engine ---
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1922058Z   Inserted: 0
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1922311Z === COMPLETE INVENTORY (29 new rows) ===
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1922920Z   (inventory query did not finish: OperationalError: (2013, 'Lost connection to MySQL server during query (timed out)'))
backfill	Run backfill for missing sources	2026-12-22T08:40:08.1923572Z   the inserted rows above are committed; only this summary is missing
backfill	Run backfill for missing sources	2026-12-22T08:40:08.2051353Z === Backfill complete ===
backfill	Commit any updated tracking files	2026-12-22T08:40:08.3033343Z Nothing to push — local HEAD matches origin/main
```

## What this establishes

Rows are now inserted (29 new rows: Claude Gainer ML 1, Super Signals 19, Regime Terminal 9, Genome DNA 0, Predictions Engine 0) and the run exits 0, but the inventory query still fails with MySQL 2013 (`Lost connection to MySQL server during query (timed out)`) and the summary is skipped.
The run is green with a partial failure, so RED is held. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-recheck.md`.
