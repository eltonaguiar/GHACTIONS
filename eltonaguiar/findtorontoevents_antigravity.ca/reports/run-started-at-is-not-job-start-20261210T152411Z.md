# `run_started_at` is not when the job started — and my own heuristic said it was

**Measured 2026-12-10T15:24:11Z.**

## What I thought I saw

Scheduled run `48568899420` reported `created_at = run_started_at = 14:31:51Z` and was still in step `13` at 15:23 —
**51.6 minutes in a step whose baseline is 29-33**. Meanwhile `alpha-engine-live.yml` declares
`cancel-in-progress: false` + `queue: max`, and my dispatch run `48567443938` was in flight from 14:24:46 to 15:11:28.

So I wrote down two candidate explanations: either the concurrency group failed to serialise, or step 13 had doubled in cost.
**Both were wrong**, and the second one would have been published as a cost regression.

## What is actually true

```
run 48568899420   created_at/run_started_at : 14:31:51Z
                  job.started_at            : 15:11:30Z   <- queued 39.6 min
                  first step started        : 15:11:30Z
                  step 13 started           : 15:12:44Z
run 48567443938   created_at 14:24:46Z -> completed 15:11:28Z
```

The scheduled run **waited 39.6 minutes** for my dispatch run to finish, then started. Concurrency did exactly what the
config says. Step 13 had been running **10 minutes**, not 51 — I had measured from `run_started_at`, which for a queued run
is the *queue entry* time, not the execution start.

## The heuristic this corrects

Earlier in this arc I used **`run_started_at == created_at`** as a signal, and wrote it up as part of the `RUN_NOT_STARTED`
signature. For this run those two fields are **equal and it started 40 minutes later** — the equality means nothing on its own.

**Refined rule:**

| observation | means |
|---|---|
| `conclusion: failure` **and** `jobs.total_count == 0` | `RUN_NOT_STARTED` — no job was ever created (still valid; the 2026-12-09 burst runs all had empty `jobs`) |
| `run_started_at == created_at` **with** jobs | **not evidence of anything about timing** — read `job.started_at` |
| a run that looks slow | compare `job.started_at`, never `run_started_at`, against `completed_at` |

The 355-workflow burst finding stands because it rested on the **empty `jobs` array**, not on the timestamp equality. But the
timestamp equality was offered as corroboration and it does not corroborate.

## The operational consequence, which is the useful part

`alpha-engine-live` serialises by design (`cancel-in-progress: false`, `queue: max`, and the comment explains why: a run must
never be killed mid MySQL sync). That means **every dispatch run of this workflow occupies the group for its full ~54 minutes and
pushes the next scheduled run back by that much.**

I dispatched `48567443938` at 14:24:46 to validate #2053; the 14:25 cron (`48568899420`) then queued behind it and lost 40
minutes of its own slot. That is a real cost of validating a fix this way on a serialised writer, and the cheap correction is to
dispatch **just after** a scheduled run completes rather than just before one.

## Status

| PR | what | state |
|---|---|---|
| #2053 | MySQL 8 reserved `system` | merged, **validated** (no `1064`) |
| #2062 | summary states the MySQL figure | merged, **validated** (`PUSH FAILED` printed) |
| #2063 | skip unchanged `run_<ts>` uploads | merged |
| #2064 | literal admin key in 4 files | merged, **verified 0 literals on main** |
| #2070 | `timestamp` → `timestamp_utc` | **merged** — validation pending the next run's snapshot count |
| #2071 | 48 admin-key URL literals | open, CI running |

`48568899420` is now the run that will first exercise **#2070 and #2062 together** — it began step 13 at 15:12:44 and will reach
step 55 later in this cycle.
