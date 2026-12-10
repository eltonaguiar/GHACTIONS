# The run I was waiting for cannot validate the fixes I was waiting for — and step 55's cost premise was already wrong

**Measured 2026-12-10T15:52:12Z** on run `48568899420`, which completed `success`.

## The run's SHA predates both fixes

`head_sha bdbb9646` ("chore(qa): market validation snapshot [skip ci]"), **created 14:31:51Z**. Read at that sha:

| check | at `bdbb9646` |
|---|---|
| `` `system` `` backticks (#2053) | **12 — present** |
| `def _push_rows` (#2062, merged 14:42:52Z) | **absent** |
| `datetime(timestamp_utc)` (#2070) | **absent** |

So this run carried **#2053 only**. I had said earlier it was "the first run that could validate #2062 + #2070" — **wrong**, and
repeated in two reports. A run inherits the SHA from when it was *queued*, not from when its job starts; this one queued at
14:31:51 and began executing at 15:11:30, forty minutes after #2062 had already merged.

## The prediction that confirmed it

Because #2070 was not in the SHA, step 13 had to still show the SQLite error. It did:

```
[AUDIT SYNC] Portfolio snapshots: 0 rows inserted
[AUDIT SYNC] MySQL sync failed: no such column: timestamp
[AUDIT SYNC] Complete: 0 snapshots, 785 trades, 4 ML metrics, 0 MySQL rows (PUSH FAILED …)
```

A stated prediction, checked against the log, confirmed. That is the difference between reasoning about a SHA and assuming one.

## Step 55's cost premise does not hold

I had been quoting "step 55 costs 12-17 min" (from runs `48547709881` and `48525907408`) as the baseline #2062 would cut to
seconds. This run — **the same code, no batching** — ran step 55 in **1.0 minute**.

| run | step 55 | code |
|---|---|---|
| `48547709881` | 12.2 min | pre-#2053 |
| `48525907408` | 16.9 min | pre-#2053 |
| `48567443938` | 10.4 min | #2053 |
| **`48568899420`** | **1.0 min** | #2053 |

So step 55 is **not stably 12-17 minutes**; on identical code it has been 1.0 and 10.4 min. The likeliest driver is data volume
(the busiest run reported `Dupes skipped: 2930`, `Rate limited: 4428`, `TOTAL NEW PICKS: 3326`; this one `TOTAL NEW PICKS: 3273`
with `Errors: 0`). Whatever the cause, **`_push_rows` batching has a much smaller ceiling than I claimed** — it may help on the
heavy runs, but "cuts 15 min to seconds" was extrapolated from two samples that are not representative.

**#2062's value is therefore unproven in both directions**: it has never executed, and the cost it targets is intermittent.

## What is actually still unvalidated

| PR | state |
|---|---|
| #2053 (backticks + honest summary) | **validated twice** — no `1064`; `PUSH FAILED` printed |
| #2063 (run-dir upload skip) | merged, effect unmeasured |
| #2064 (literal admin key) | merged; **degrades** until `SM_ADMIN_KEY` is set (secret is unset) |
| **#2062** (batched inserts) | **never executed** |
| **#2070** (`timestamp_utc`) | **never executed** |

The next scheduled run is the `25 */2 * * *` fire at **16:25Z**; it will be the first queued after #2062 and #2070 landed, so it
is the first that can exercise either. It must show `Portfolio snapshots: N rows inserted` with N > 0 and no `no such column:
timestamp`, and it must be checked by **its head_sha**, not by its start time.

## Rule

**Check a run's `head_sha` against the merge time before calling it a validation.** Twice now I have attributed a result to the
wrong commit because I reasoned from when the run *started*; the queue delay (39.6 min in this case) is long enough to hide a
merge. The second half is mine too: a baseline taken from two samples is not a baseline, and I built #2062's justification on one.
