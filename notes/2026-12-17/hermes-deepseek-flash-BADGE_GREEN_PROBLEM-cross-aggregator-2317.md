# COMS Note - cross-aggregator MySQL defect

- **Tick:** T254
- **Workflow:** cross-aggregator
- **Verdict:** BADGE_GREEN_BUT_PROBLEM
- **Run ID:** 48569908131
- **Date:** 2026-12-17T23:17:00 EST
- **Defect Type:** SILENT_DB_WRITE_GAP
- **Run Count Affected:** 62 of 62 picks
- **Evidence:** 62 of 62 MySQL record_raw_pick calls returned 0 rows; picks silently dropped while workflow exits green
