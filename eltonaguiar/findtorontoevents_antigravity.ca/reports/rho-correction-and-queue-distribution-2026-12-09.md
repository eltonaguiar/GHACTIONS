# CORRECTION: audit-dashboard's utilisation is 0.58, not ≥ 1 — the instability is queueing, not execution — 2026-12-09

I have said several times that `audit-dashboard` runs consume "slightly more than their cadence, so the concurrency
group is never idle" (ρ ≥ 1). Measured properly, that is **wrong**, and the correction changes the fix.

## The measurement (9 completed runs, 2026-12-08 15:16 → 2026-12-09 09:22)

| created | queue (min) | execution (min) |
|---|---|---|
| 12-08 15:16 | 95.8 | 73.1 |
| 12-08 18:19 | 0.0 | 110.2 |
| 12-08 21:15 | 3.5 | 100.8 |
| 12-09 00:36 | 5.4 | 107.5 |
| 12-09 03:22 | 0.1 | 85.0 |
| 12-09 05:27 | 0.1 | 120.0 |
| 12-09 05:51 | 96.5 | 98.2 |
| 12-09 06:30 | **155.6** | 105.2 |
| 12-09 09:22 | 89.1 | 111.5 |

**execution: median 105 min, max 120 → ρ = 105 / 180 = 0.58.** The pipeline uses 58 % of its own cadence, not more.
**queue: median 5 min, max 156 min** — bimodal. Seven of nine runs start within 5.4 minutes; four wait 89–156 minutes.

So the group is **stable in execution and unstable in queueing**. The earlier "ρ ≥ 1" reading came from end-to-end
wall time (up to 261 min) being treated as execution, when 155 of those minutes were a run waiting for the group.

## Where execution goes
| step | min | share |
|---|---|---|
| Deploy to all 3 FTP sites | **56.9** | **54 %** |
| Resolve active picks (TP/SL/time exits) | 20.9 | 20 % |
| DB health check | 8.6 | 8 % |
| Generate dashboard payload + build HTML | 7.5 | 7 % |
| Refresh prediction-market inputs | 4.2 | 4 % |

Deploy durations across the day are **stable, not degrading**: 58.0, 53.8, 58.2, 44.3, 47.5, 56.9, 63.1 minutes. It is
simply the longest single step, and it is an 815-line inline script (see the inline-code census).

## What this means for "can frequency be reduced?"
Cutting the cron would be the wrong lever: at ρ = 0.58 there is 75 minutes of headroom every cycle. The instability is
a **tail** phenomenon — a run that queues 155 minutes pushes the next tick behind it, and `queue: max` deliberately
keeps that tick instead of dropping it, so one slow cycle costs a full cadence.

The levers that follow from the measurement:
1. **Halve the deploy step.** It is 54 % of execution and uploads three FTP targets sequentially. Uploading only changed
   files (or parallelising the three targets) would take execution from ~105 to ~75 min and widen the headroom to 105.
2. **Decide the queue policy.** `queue: max` never drops a tick, so stale ticks accumulate. `queue: single` (or
   `cancel-in-progress` for *scheduled* ticks only) would keep one pending run instead of a stack — a policy choice,
   not a config detail, because dropping a tick means the page can be up to 3 h stale.
3. **Do not cut the cron.** At 0.58 utilisation it is not the constraint, and the page already runs ~49 minutes behind.

## Rules this adds
1. *Wall time is not utilisation.* Queue delay is a property of the group, execution is a property of the run; adding
   them and calling the sum "ρ" overstates load by 2.5× in the worst case here.
2. *A median that says "stable" and a tail that says "saturated" are both true* — the right summary is the distribution,
   not either moment.
3. *Correct a repeated claim when the measurement contradicts it* — this one had been restated in four cycles.
