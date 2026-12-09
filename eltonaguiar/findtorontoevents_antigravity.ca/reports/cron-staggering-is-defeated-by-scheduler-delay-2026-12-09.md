# Cron staggering is defeated by the scheduler's own delay — 2026-12-09 (wakeup 130)

This estate staggers crons on purpose: `:02`, `:03`, `:06`, `:11`, `:12`, `:22`, `:25`, `:31`, `:34`, `:36`, `:39`,
`:41`, `:42`, `:43`, `:46`, `:49`, `:52`, `:55` — the comment in `meme-scanner-v2.yml` even says *"staggered off :26 to
avoid 3-way collision with 6-59/10"*. Staggering assumes the run starts near its scheduled minute. It does not.

## Measured dispatch delay (60 runs, 6 workflows, 2026-12-09)

Delay = minutes between the scheduled cron slot and the run's `created_at`.

| workflow | cron minutes | runs | median delay | max |
|---|---|---|---|---|
| `momentum-catcher` | 12, 42 | 10 | **5.7 min** | 18 |
| `winner-pattern-scanner` | 22, 52 | 10 | 6.5 | 24 |
| `tv-paper-tpsl-watchdog` | 11, 41 | 10 | 7.9 | 19 |
| `regime-terminal` | 6, 36 | 10 | 9.2 | 24 |
| `polymarket-signals` | 2, 32 | 10 | 10.7 | 29 |
| `gainer-predictor` | 3 | 10 | **14.9** | **56** |

**Aggregate: median 9.6 min, mean 11.6, p90 23.6, max 56. 28 of 60 runs (47 %) started more than 10 minutes after
their scheduled minute.**

## Why this matters more than it looks
1. **The staggering is mostly imaginary.** Slots 4–5 minutes apart (e.g. `:22` vs `:25`) are separated by less than
   half the median delay. Two workflows "staggered" five minutes apart land in the same minute roughly half the time,
   which is precisely the collision the staggering was meant to avoid. Finer staggering cannot fix a 10-minute jitter.
2. **A 30-minute cadence is really 30 min ± 10.** Consecutive runs of a `:22,:52` workflow can be 20 or 40 minutes
   apart. Any freshness claim should read "every N minutes, plus a median 10" — not "every N".
3. **It explains validation latency that looks like a stall.** `gainer-predictor`'s 12:03 tick had produced no run by
   12:17; its median delay is 14.9 min, so that is normal, not broken. I have twice had to talk myself out of calling
   a scheduled tick "missing" when the scheduler simply had not dispatched it yet.
4. **335 scheduled workflows share one scheduler.** That is the plausible cause, though I have not proven causation —
   what is measured is the delay and its spread, not its mechanism.

## What actually reduces collisions (if that is the goal)
- **Separate the hour, not the minute.** A workflow that must not overlap another should sit in a different minute
  *band* (e.g. `:05` vs `:35`), not 3 minutes away.
- **Make the work idempotent rather than the schedule distinct.** `queue: max` already lets a run queue instead of
  vanish; a lock file inside the job is what actually serialises overlapping work.
- **Fewer, bigger runs.** Three 10-minute jobs staggered 4 minutes apart collide; one 30-minute job cannot collide
  with itself.

## What is *not* a fix
Adding more cron entries to "spread the load" — delaying each additional run by the same jitter, while multiplying the
number of runs that can land together. This is the `meme-scanner-v2` shape: a 10-minute scan plus two extra crons at
`:28`/`:29`, which is 32 extra runs/day inside the jitter window of the main cadence.

## Rule this adds
*A stagger smaller than the scheduler's jitter is not a stagger.* Measure the dispatch delay (cron slot vs `created_at`)
before treating minute-level cron placement as collision control; with a median delay near 10 minutes, only
hour-scale separation or in-job locking actually serialises anything.

## Validation status
`gainer-predictor`'s fix (`0b8386b0e7`) is still awaiting a run — its 12:03 tick had not dispatched by 12:17, which is
inside the delay distribution above. `e2e59c6995` likewise waits for an `audit-dashboard` run that starts after 11:17.
