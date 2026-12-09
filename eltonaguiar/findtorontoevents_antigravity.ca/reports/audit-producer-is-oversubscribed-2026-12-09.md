# The audit producer is now over-subscribed: ρ = 1.45, and the backlog grows — 2026-12-09 (wakeup 132)

Run **48269989336** crossed its own cron interval while I was watching it. That converts "the dashboard feels
behind" into a queueing result with measured inputs.

## Measured
| quantity | value |
|---|---|
| cron interval (arrival rate) | **180 min** (`10 */3 * * *`) |
| current run, schedule tick → now | 09:22 → 12:22 = **180 min**, still running |
| its job | started 10:51, **91 min so far** |
| of which the FTP deploy step | started 11:39:17, **43 min and counting** |
| previous schedule run (48244247771) | 06:30 → 10:51 = **261 min** total |

Arrival interval 180 min; service time takes 180–261 min. **ρ = service / arrival = 1.0 to 1.45.**

At ρ ≥ 1 a queue does not settle: it grows. With the measured 261-minute case, the producer falls **~1.5 h behind
per 3-hour tick ≈ 3.6 runs/day** — and `concurrency: queue: max` will happily hold up to **100** of them, each one
still taking ~3 h. That is not a slow system, it is an unstable one.

## What this explains, without invoking a bug
- The 09:22 tick's job did not start until **10:51** — 89 minutes behind an earlier run.
- `e2e59c6995` (landed 11:17) still has no build; the only run in flight began at 10:51, before the commit.
- The page's payload ages are bounded today (42 min at 12:15) only because a run happened to complete at 11:33 —
  the *steady state* under ρ>1 is unbounded staleness, not a stable ~1 h.

## What would fix it (ratios, not optimisations)
1. **Halve the frequency: `10 */6 * * *`.** Arrival 360 min against a 261-min worst case gives **ρ = 0.72** — a
   stable queue with ~99 min of slack. Freshness becomes a *guaranteed* 6 h instead of an unbounded "maybe 3 h".
2. **Or shrink the service time** below 180 min: the FTP step alone is 43 min of it, for 3 targets of the same
   payload. Removing one redundant target, or publishing `dashboard_data.json` first instead of last, would buy
   most of the needed margin.
3. **Not** `cancel-in-progress: true`, which would kill a 3-hour run mid-deploy and leave a subset of sites stale
   (the 2026-12-08 incident).

I have not changed the cron. The choice between "3-hourly that cannot keep up" and "6-hourly that can" is a
freshness-policy decision, and the same file's history shows freshness was traded deliberately before.

## The failure to watch for
If the current run reaches its 145-minute job timeout (≈13:16Z), it will fail with a truncated deploy — and the
queued runs behind it start even later. A run that times out at the deploy step publishes to some targets and not
others, which is the exact inconsistency the sequential per-target verification was written to expose.

## Rule this adds
*A producer whose service time meets or exceeds its cron interval is not slow, it is unstable.* Compute
service/arrival before adding a schedule or a target; ρ ≥ 1 means the backlog, not the latency, is the thing that
grows — and `queue: max` turns that into a long tail of stale runs rather than a visible drop.
