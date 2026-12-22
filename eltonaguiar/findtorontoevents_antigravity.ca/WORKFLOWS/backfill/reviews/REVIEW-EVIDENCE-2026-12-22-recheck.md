# backfill — re-check 2026-12-22 (rows now inserted; inventory query still times out)

**Verdict: RED**

**Run:** 51012682643 (event: schedule, attempt 1, created 2026-12-22T08:38:03Z, completed 2026-12-22T08:40:11Z, conclusion: success, head `c20ebe1d5565`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 10:36 EST (2026-12-22T10:36:00Z)

## Prior RED (run 50466198345, 2026-12-19T08:37:22Z)

Recorded as: MySQL 2013 timeout in `backfill_missing_sources.py:382`, retries 1/3+2/3 exhausted, terminal exit 1, nothing pushed (in `reviews/` and meta verdict_note).

## Cited log lines (run 51012682643)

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

## What changed and what did not

- Changed: the run concludes success, inserts 29 rows across the 5 sources (1 + 19 + 9 + 0 + 0), and prints `=== Backfill complete ===`.
- Not changed: the trailing COMPLETE INVENTORY query still hits MySQL 2013 (`Lost connection to MySQL server during query (timed out)`). The script treats it as non-fatal (`the inserted rows above are committed; only this summary is missing`), so a partial log is produced without a failed run.
- Verdict stays RED until a run prints the COMPLETE INVENTORY summary without the 2013 error.

## Method

Run id from `/actions/workflows/backfill.yml/runs?branch=main`; lines checked as exact substrings of `gh run view 51012682643 --log`.
