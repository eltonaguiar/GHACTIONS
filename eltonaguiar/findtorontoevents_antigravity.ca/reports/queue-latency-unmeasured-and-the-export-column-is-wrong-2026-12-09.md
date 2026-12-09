# Queue latency is unmeasured, unbounded, and the export's column for it is wrong — 2026-12-09 (wakeup 99)

## Three runs, one job, a 1,500× spread
`audit-dashboard` → `generate-and-deploy`, measured as `run.created_at → jobs[0].started_at`:

| run | created | job started | **queue** | exec |
|---|---|---|---|---|
| `48220442829` | 03:22Z | 03:23Z | **0.1 min** | 85.0 min |
| `48239164655` | 05:51Z | 07:27Z | **96.5 min** | 98.2 min |
| `48244247771` | 06:30Z | 09:05Z | **155.6 min** | >59 min, still in the deploy step at 10:05Z |

Same workflow, same job, same repo, same day. No average can describe that, which is the first reason it has to be
reported separately from duration.

## The usage export's `Avg queue time` column contradicts it by three orders of magnitude
`_state/usage/2026-12/job_failure_b.csv`, row `generate-and-deploy`:

```
Avg run time 4,547,648 ms = 75.8 min      Avg queue time 11,646 ms = 0.19 min      Job runs 22
```

Two of those 22 runs queued **96.5 and 155.6 minutes**. A 155-minute wait inside a 22-run average cannot be 0.19
minutes — so the column is not measuring run-creation → job-start. Whatever it measures, it is not the wait that
matters, and using it would have led to the conclusion "queueing is negligible, 0.40 min weighted across 417 rows,
14.4 % of run time".

**That is the trap:** the estate-wide number from the export looks fine (0.40 min weighted mean, 14.4 % of run time),
while a single measured run sat 2h35m before its job existed on a runner.

## Why the distinction has teeth here
- A job's `timeout-minutes: 115` starts at **job** start (09:05), not run creation (06:30) — so 155 minutes of waiting
  never touches the budget that exists to bound the run.
- While waiting, `48244247771` holds the `dashboard-publish` concurrency group, so the **09:22Z scheduled run stayed
  `pending` past 10:05Z** — an entire 3-hourly cycle with no verdict for `/audit`.
- The freshness tripwire is fail-hard at **3 h**, against 155 min queue + ~100 min execution. It fires on lateness,
  not on a data defect, and the page then reports a stale surface as if the producer had failed.

## What this adds to the corpus
`_state/cost-and-load-2026-12-09.json` now carries a `queue_latency` block (commit `649085d8`) with the three
measurements, the export contradiction, and two rules:

1. **Report queue latency separately from execution time.** The API sets `run_started_at` at creation, so
   `updated_at − run_started_at` = queue + execution. Every "run duration" in this corpus conflates them; for
   `48239164655` the 194.7 min I quoted is **96.5 queue + 98.2 execution**.
2. **Never derive capacity conclusions from the export's queue column.** Compute `created_at → jobs[0].started_at`
   per run. It costs one API call per run and it is the only figure that matches reality.

## Unchanged open item
`copy-trader-intelligence`'s 09:53Z tick still had no run at 10:05Z (12 min late; workflow `state: active`, cron
intact, 21 other scheduled runs landed on time). Jitter, unproven either way — its Nansen/Dune validation stays
`PENDING_VALIDATION`.
