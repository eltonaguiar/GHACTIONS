# Correction: strategy-exploration is 41 min, not 24 - and it is not "running long" — 2026-12-09 (wakeup 25)

## The error
From wakeup 14 onward I described the hub regen's runtime as "~24 min" and, in wakeups 24 and 25,
called the in-progress run "running long" at 34-36 min. Both came from **one** run
(`48222099705`, 04:00 -> 04:24) and I never checked the distribution.

Measured now, last 14 completed runs of `strategy-exploration.yml`:

| duration (min) | started | conclusion |
|---|---|---|
| 48.9 | 03:35 | success |
| 46.8 | 00:36 | success |
| 32.4 | 18:20 | success |
| **0.0** | 17:02 | failure |
| **0.0** | 14:02 | failure |
| 51.9 | 12:23 | success |
| 46.0 | 06:25 | success |
| 47.5 | 00:36 | success |
| 36.9 | 23:25 | success |
| 1.3 | 23:23 | cancelled |
| 46.3 | 18:20 | success |
| **0.0** | 14:02 | failure |
| 31.6 | 12:23 | success |
| 46.8 | 06:34 | success |

**median 41.4 min, max 51.9.** So the run currently at 36 minutes is *below* median - it is fine, and
the "24 min baseline" I kept comparing against was the outlier, not the norm.

## What that actually means for cost
`strategy-exploration` fires roughly every 3-6 hours (crons resolve to 12:23, 18:20, 00:36, 06:25 UTC)
at ~41 min each: about **8 runs/day x 41 min = ~328 min/day**.

For scale, from wakeup 19's measurement: `ci-tests` is ~3,780 min/day, `no-stale-db-passwords` ~282,
`conflict-marker-check` ~218. So this workflow is in the same order as the busy guards - not the
runaway, but not free either, and its cost is almost entirely the class-panel refresh (31 symbols) plus
the strategy sweep.

## A second signal in the same data
**Three of fourteen runs took 0.0 minutes and failed.** A scheduled run that dies before any step
executes is a startup failure - an invalid workflow file at that commit. Those are 12-07 14:02,
12-08 14:02 and 12-08 17:02, i.e. the same window in which `now-scanner.yml` and `master-picks-health.yml`
were carrying duplicate top-level keys (wakeup 20). It is the same class again: the file, not the code,
was invalid, and it fails with no logs.

## Why this matters beyond the arithmetic
I have now made the same mistake three ways: **asserting elapsed time from a timestamp** (wakeups 14,
17), **calling a run "wedged"** at 7 minutes (wakeup 17), and **anchoring a baseline on n=1** (this one).
The fix is mechanical - pull the distribution before characterising a duration: `?per_page=15`, compute
`updated_at - run_started_at`, take the median. A single run is an anecdote.
