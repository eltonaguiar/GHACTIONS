# `alpha-engine-live` costs ~10.8 runner-hours a day, and 12-17 of those minutes are row-at-a-time INSERTs

**Measured 2026-12-10T14:36:47Z** from the two completed baseline runs, not from the usage export.

## The workflow

`cron: '25 */2 * * *'` — **12 runs/day**, each a **~54-minute job**:

| run | job wall clock | step 13 `Full cycle` | step 55 `Full MySQL sync` | step 57 `Commit results` |
|---|---|---|---|---|
| `48547709881` (12:38, schedule) | 53.6 min | 33.0 min | **12.2 min** | 2.2 min |
| `48525907408` (10:31, schedule) | 53.9 min | 28.8 min | **16.9 min** | 1.8 min |

12 × 54 min ≈ **10.8 hours of runner time per day for one workflow** — 45% of a calendar day, and roughly **330 hours a
month**. Step 13 (the scanner cycle) is irreducible without changing what the workflow does. **Step 55 is not**: it is
12-17 minutes of pure round-trip latency.

## Why step 55 is slow

`sync_to_mysql()` issued **one `cursor.execute(INSERT ...)` per row** — up to 500 portfolio snapshots + 2,000 trade rows +
100 ML metrics = **2,600 network round trips** to `mysql.50webs.com` per run, defended by `except Exception: continue`, so a
failure cost a slow round trip and left no trace.

**PR #2062** adds `_push_rows(cursor, stmt, params_list, chunk=250)`: `executemany` per 250-row chunk, and on a chunk-level
failure it retries that chunk **row by row**, so the old per-row tolerance is preserved — one malformed pick cannot discard 249
good ones. Rejected rows are now counted and printed. Applied to all three MySQL loops; the five remaining per-row loops are
local SQLite writers and are deliberately untouched.

Expected effect: 2,600 round trips → **~11**, and step 55 from ~15 min to seconds. **Not yet measured** — that needs a
post-merge run of the workflow, and #2053 had to land first (it did) or every snapshot insert would still have failed.

## The frequency answer, concretely

This is the same question the loop keeps asking — *can the most frequent jobs be reduced?* — answered with minutes instead of
run counts:

- **#2062 removes the latency, not the cadence.** It should take ~15 min off each of 12 daily runs ≈ **3 runner-hours/day**
  recovered without losing a single run.
- **Changing cadence is a separate decision.** 12 runs/day of a scanner is a product choice; 12 runs/day each spending 15
  minutes on inserts was not.

## Validation run: genuine, and still going

`48567443938` (`workflow_dispatch`) — its head SHA is **`5d94403b`, which is the #2053 merge commit**, and `audit_sync.py` at
that SHA carries the 12 backticked `` `system` `` occurrences and the `PUSH FAILED` guard. **So it is a real validation of the
fix, not a run on stale code.** It was at step 13/62 when checked, and step 13 alone takes 29-33 min, so it should reach step 55
around 15:15Z. It must print `[AUDIT SYNC] MySQL: N rows pushed` with N > 0 and no `1064`.

## Correction: my report timestamps have been running ~50 minutes ahead

I had been advancing the UTC stamp by hand between cycles. Two reports this session are labelled **~50 minutes later than they
were written** (`…T1505Z` and `…T1520Z` were written around 14:05Z and 14:20Z; this one is stamped from
`datetime.now(utc)` = **2026-12-10T14:36:47Z**). The measured values in them are unaffected — run ids, durations and log lines are facts — but
anyone ordering corpus events by filename timestamp should know the drift existed. From here the stamp comes from the clock,
never from the previous stamp plus an estimate.
