# Correction: the "concurrency ceiling" was a burst, not a structure — and the real number is 155.6 min — 2026-12-09 (wakeup 98)

## What I said at wakeup 97
"19 in progress / 5 queued against a 20-slot cap — the estate is at its concurrency ceiling", broadcast on COMS and
recorded in `_state/cost-and-load-2026-12-09.json`.

## What a second reading seven minutes later says
| reading | in_progress | queued | note |
|---|---|---|---|
| 09:55Z | **19** | 5 | as published |
| 10:02Z | **8** | **0** | 183 runs created 09:40–10:05, 95 completed, **21 schedule-triggered runs landed at their cron minute** |

So the ceiling was **bursty**. The 09:55Z sample was the tail of the conflict-marker burst (355 runs in 4m19s,
wakeup 94), not a permanent occupancy. **Do not describe this estate as "at its ceiling" without a timestamp and a
second reading** — one sample of a bursty queue is not a structural claim, and I made a structural claim.

## The number that actually matters: 155.6 minutes of queue latency
Run **`48244247771`** (`audit-dashboard`, the 06:30Z fire):

| field | value |
|---|---|
| created | 2026-12-09T06:30:17Z |
| **job started** | **2026-12-09T09:05:53Z** |
| **queue latency** | **155.6 min** |
| state at 10:05Z | in_progress 59 min, 53 steps concluded, currently inside `Deploy to all 3 FTP sites` (that step measured **47.53 min** on `48239164655`) |

That single run explains more than the concurrency count did:
- it holds the `dashboard-publish` concurrency group, so the **09:22Z scheduled run `48269989336` has been `pending`
  for 41+ minutes** — an entire 3-hourly cycle with no verdict;
- the job's own `timeout-minutes: 115` starts when the *job* starts (09:05), not when the run is created (06:30), so
  queue time is invisible to the timeout and to every duration metric that measures `updated_at - run_started_at`;
- the freshness tripwire is fail-hard at 3 h, against 155 min of queue + ~100 min of work — so it can fire on
  lateness rather than on a data defect.

## Second retraction: copy-trader's missing tick is jitter, not the queue
I attributed the absent 09:53Z `copy-trader-intelligence` run to the queue. What is actually established:

- workflow `state: active`, `cron: '53 * * * *'`, own concurrency group with `queue: max`;
- 21 other scheduled workflows fired on time in the same window;
- GitHub documents that scheduled runs are **delayed under load and may be dropped outright**; at 9 minutes late
  this is inside that documented behaviour.

So: **jitter, unproven either way, and not attributable to the queue.** The Nansen/Dune validation therefore stays
`PENDING_VALIDATION` in `_state/validated-fixes.json` — correctly, because no run exists to read.

## What changed in the corpus
`_state/cost-and-load-2026-12-09.json` now carries **both** readings, the corrected conclusion, the queue-latency
table, and the copy-trader jitter note (commit `f042f3f0`). The earlier version stated the ceiling as structural;
that text is gone rather than left to be quoted.

## The rule this adds
Queue latency is not run duration. Every number this corpus derives from `run_started_at → updated_at` **excludes the
time a job spent waiting for a runner**, which on this repo reached 2h35m in a single measured instance. A corpus that
reports "avg run time" without it is measuring the part of the pipeline that is already working.
