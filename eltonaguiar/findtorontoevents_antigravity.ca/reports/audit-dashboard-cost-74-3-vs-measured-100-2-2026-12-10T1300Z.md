# audit-dashboard: the cost note said 74.3 min; the last 12 completed jobs say 100.2

**Measured 2026-12-10T~13:00Z** from the jobs API (`started_at`/`completed_at` per step), not from the run record and not from a badge.

## Why this replaces the number in `meta.json`

`meta.json.cost.avg_minutes_per_run` is **74.3**, derived from the 2026-12 usage export over 76 runs. That window includes
faster runs. The last 12 *completed* jobs are materially slower:

| run | date | conclusion | job | resolve | deploy | db health | commit |
|---|---|---|---|---|---|---|---|
| 48504566889 | 12-10 | success | 80.1 | 16.1 | 36.4 | 8.7 | 0.3 |
| 48495973009 | 12-10 | success | 77.7 | 20.3 | 31.8 | 8.5 | 0.2 |
| 48471564556 | 12-10 | failure | 77.6 | 16.5 | 32.5 | 8.3 | 2.1 |
| 48442004631 | 12-10 | success | 77.6 | 16.3 | 33.9 | 8.3 | 2.1 |
| 48396214860 | 12-09 | success | 84.2 | 18.5 | 34.2 | 9.2 | 2.1 |
| 48347967262 | 12-09 | success | 112.5 | 20.0 | 63.5 | 9.2 | 1.9 |
| 48320175982 | 12-09 | success | 107.6 | 17.3 | 63.0 | 8.8 | 0.4 |
| 48301631632 | 12-09 | success | 102.1 | 20.4 | 50.7 | 9.3 | 3.0 |
| 48269989336 | 12-09 | failure | 111.5 | 20.4 | 63.1 | 9.0 | 1.2 |
| 48244247771 | 12-09 | success | 105.2 | 20.9 | 56.9 | 8.6 | 1.4 |
| 48239164655 | 12-09 | failure | 98.2 | 21.6 | 47.5 | 8.2 | 1.6 |
| 48236155786 | 12-09 | cancelled | 120.0 | 17.1 | — | 9.3 | 1.4 |

- **job: median 100.2, min 77.6, max 120.0** (n=12). The corpus figure of 74.3 is **26 min low on the median**.
- **deploy: median 47.5, min 31.8, max 63.5** (n=11) — **≈47% of the median job**, and it varies **2×** across runs on the
  same three hosts. This is the single largest line and the least stable one.
- **resolve: median 20.0, min 16.1, max 22.9** (n=13) — stable; the step that looked like a 40% regression mid-run was simply
  the **slow end of its known range**, not a new failure mode. (Correction to my own earlier reading of that run.)
- **db health: 8.2–9.3** — no room to win there.
- **commit: 0.2–3.0** — negligible; the 11-minute git dance is a historical note, not current behaviour.

At 4-hourly cron (240 min), a **100-min median job** occupies 42% of its own schedule, and the observed **120-min max** occupies
half. `concurrency: dashboard-publish` with `cancel-in-progress: false` means a slow run makes the next one *wait*, so this shows
up as publish lag rather than as a red run.

## Method correction — do not use `run.updated_at`

Run `48244247771` reports a run wall time of **260.8 min** but its job ran **105.2 min**. The run record's `updated_at` lags
well past the job's completion. Any per-run duration taken from `run_started_at → updated_at` overstates this workflow by up to
**2.5×**. Use the job's `started_at`/`completed_at`, or a step's. The 145-min `timeout-minutes` is therefore **not** as close
to the observed max as a run-level reading would suggest: measured job max is 120.0, so the buffer is 25 min.

## What was checked and found already fixed

The workflow's own comments claim the repo `.git` grew to **~19 GB** because a 44 MB `dashboard_data.json` was committed hourly.
Measured: the repository is **6.06 GB**, and the commit step (line ~1157) explicitly **skips** `dashboard_data.json` and
`dashboard_payload.json` — the 2026-05-22 bloat fix is in place and working. Do not re-file that as an open defect; if the
number is ever quoted again it should be 6.06 GB with a date.

Consumers were checked too: **27 workflows mention the payload and ~18 state it is gitignored and fetch
`https://findtorontoevents.ca/audit/data/dashboard_data.json`**. That is why skipping the commit is safe.
