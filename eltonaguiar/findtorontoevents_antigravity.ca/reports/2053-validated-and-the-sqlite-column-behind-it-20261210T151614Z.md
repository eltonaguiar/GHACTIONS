# Validated: the reserved word is gone. Behind it, a SQLite column that never existed.

**Run `48567443938` completed `success` at 2026-12-10T15:16:14Z** — the first run carrying #2053. All three claims below are read out of
its logs, not inferred.

## 1. #2053 is validated — the `1064` is gone

The `Full cycle` step no longer raises the MySQL parse error. Before the fix, in run `48547709881`:

```
[AUDIT SYNC] MySQL sync failed: (1064, "... near 'system VARCHAR(64), equity DOUBLE, positions INT' at line 4")
```

In this run, step 13 prints no `1064` at all. **The DDL now parses**, which is what the backticks were for.

## 2. #2062's summary guard is validated — and it immediately earned its place

```
[AUDIT SYNC] Complete: 0 snapshots, 785 trades, 4 ML metrics, 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)
```

Before #2062 that line read `Complete: 0 snapshots, 785 trades, 4 ML metrics` — a **total push failure printed as a healthy
sync**, because the MySQL clause was omitted whenever the count was 0. The guard is live on `main` and states the failure.

## 3. The next defect, exposed only because the first one was fixed

```
[AUDIT SYNC] Portfolio snapshots: 0 rows inserted
[AUDIT SYNC] MySQL sync failed: no such column: timestamp
```

`no such column:` is **SQLite's** format, not MySQL's. `portfolio_snapshots` declares `timestamp_utc` / `timestamp_est`
(`alpha_engine/audit_sync.py:240-241`) and has **no `timestamp` column** — only `ml_performance` does. The SELECT at line 980
threw before a single MySQL insert was attempted, the outer handler printed `MySQL sync failed`, and the summary counted 0
snapshots.

**PR #2070** filters on `datetime(timestamp_utc)` and reads params from `r["timestamp_utc"]`. `datetime()` parses the stored
text so a `T`/microsecond format cannot compare wrong the way raw string comparison would. `ml_performance`'s
`r["timestamp"]` is correct and untouched.

What the next run must show: `Portfolio snapshots: N rows inserted` with N > 0, `MySQL: M rows pushed` with M > 0, and no
`MySQL sync failed` line.

## 4. The step is green anyway — the masking wrapper is still there

Step 13 concluded **success** while printing `MySQL sync failed` and `0 snapshots`. The failure is swallowed inside the step, so
the job's colour never carried it. That is the SILENT_FAILURE mechanism this row was filed under, and it is unchanged — fixing
the two errors does not fix the wrapper that hides the next one.

## 5. The separate full-sync step succeeded on its own terms

Step 55 `Full MySQL sync (all sources)` — a **different script** from `audit_sync.py` — succeeded in **10.4 min** (baselines
12.2 and 16.9) and reported:

```
SYNC COMPLETE
  Active picks inserted:  581
  Closed picks inserted:  20
  Closed picks updated:   2705
  SQLite picks inserted:  2725
  BT trades inserted:     23954
  Dupes skipped:          2930
  Rate limited:           4428
  Errors:                 0
  Sources processed:      68
  TOTAL NEW PICKS:        3326
MySQL sync OK on attempt 1
```

So the *bulk* picks sync was never the broken one; the broken path is the smaller portfolio-snapshot/trade/ML push inside
`audit_sync.py`. Worth separating in the corpus, because "the MySQL sync is failing" was ambiguous between two different
scripts writing to the same database.

## Status of the three fixes

| PR | what | state |
|---|---|---|
| #2053 | MySQL 8 reserved `system` | **validated** — no `1064` in run `48567443938` |
| #2062 | summary states the MySQL figure | **validated** — `0 MySQL rows (PUSH FAILED …)` is printed |
| #2070 | `timestamp` → `timestamp_utc` in the snapshot query | **open**, awaiting CI |

**Both validated fixes are fixes to *visibility* and to one DDL.** Neither makes the portfolio snapshots reach MySQL — that
still needs #2070, and #2070 is not validated until a run prints a non-zero snapshot count.
