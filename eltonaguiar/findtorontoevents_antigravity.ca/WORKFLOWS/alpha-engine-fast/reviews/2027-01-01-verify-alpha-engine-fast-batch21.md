# Verify alpha-engine-fast - 2027-01-01 (badge backlog, batch 21)

- Run: 53087053918 (newest run of this workflow, schedule, main)
- Verdict: **SILENT_FAILURE**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01T04:45:47.1665751Z   SUMMARY: 10 closed (TP=3, SL=7, stale=0, forex_expiry=0), 35 still active, 0 dupes removed
2027-01-01T04:45:47.1666178Z   Saved 35 active picks
2027-01-01T04:47:01.7866205Z no change to the fast-variant data; nothing to commit
2027-01-01T04:47:01.8196480Z Nothing to push — local HEAD matches origin/main
2027-01-01T04:41:39.3933771Z   [ML] Failed to load model: No module named 'xgboost'
2027-01-01T04:44:29.6105909Z   [META-LABELER] Skipped (non-fatal): float() argument must be a string or a real number, not 'NoneType'
2027-01-01T04:45:47.1669591Z   [SPORTS_BETTING] Skipped (non-fatal): string indices must be integers, not 'str'
2027-01-01T04:47:01.3495063Z   [KPI] Monitoring skipped (non-fatal): 'str' object has no attribute 'get'
```

## Mechanism

The scanner did real work (10 closed, 35 still active, 626 total closed picks saved), but this run produced nothing to commit and nothing to push, while several subsystems failed as non-fatal: the ML model could not load (no xgboost), the meta-labeler raised a TypeError, sports betting raised a TypeError, KPI monitoring raised an AttributeError, and DNA mutation imports were missing.

## Caveat

Green badge over multiple swallowed exceptions and no commit/artifact from this run; stays SILENT_FAILURE.

## Next run must show

A commit or artifact carrying this run's 35 active picks, and each non-fatal skip either fixed or annotated as silent-ok with a reason.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
