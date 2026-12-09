# audit-dashboard's timeout was set below the file's own measured maximum — 2026-12-09 (wakeup 64)

## The line pair
`.github/workflows/audit-dashboard.yml`:

```
L5 : # 2026-11-16: measured runtime is 63-125 min (timeout-minutes: 115) — LONGER
L96: timeout-minutes: 115  # Long generator + commit/push + FTP; 90m still saw mid-step cancellations (stale /audit).
```

The cap is **115**. The same file states the measured maximum is **125**. Ten minutes of every
observed-long run sits outside the cap by the author's own number, and a run cancelled there is
cancelled inside FTP.

## Observed tonight, with job-level timestamps
Run `48236155786` (head `e8419d1b`), job `generate-and-deploy`:
`started_at 2026-12-09T05:27:36Z`, still `in_progress` at 07:24Z — **116.5 min of job time**, 53 of 60
steps complete, currently inside **`Deploy to all 3 FTP sites (sequential, per-target verified)`**.
That is the cap expiring during the one step whose partial completion produces a stale `/audit` —
the exact failure the 90→115 bump was made to stop.

## A correction I had to make measuring this
Durations computed as `updated_at − run_started_at` **include concurrency-queue time**, and
`timeout-minutes` starts only when the job starts. My first pass reported "6 of 37 completed runs
reached ≥115 min", which is not the same claim as "6 were killed by the cap" — a run can sit queued
for an hour behind `cancel-in-progress: false` and still have a short job. The observed range also
includes 239.3, 208.2 and 176.7 min wall-clock, all `failure`; those are queue-inflated or hung, and
neither proves the cap fired. **Tonight's job timestamp is the clean evidence; the aggregate is not.**

## The fix — `346048bf5b33`
`timeout-minutes: 115` → **`145`**, with the reasoning in-file. Justification, measured:
- longest **successful** job in the last 37 runs: **131.7 min** (`48002052899`) — above the old cap,
  so a legitimate run of that length could not have finished;
- longest observed wall-clock (failure/hang): 239.3 min — 145 still terminates a hang long before that;
- repo is **public**: runner minutes are not billed, so raising the cap costs wall time on one job,
  not money.

Verified on readback: `timeout-minutes` is 145, 57 steps intact, no CRLF introduced, 128,075 B.

## Why the earlier 8-minute commit budget is not the same kind of defect
`strategy-exploration.yml` sets `MAX_TOTAL_SECONDS: "480"` for `safe_commit_push.sh`. The script's
knobs are `GIT_NET_TIMEOUT=120`, `GIT_PULL_TIMEOUT=75`, `SAFE_COMMIT_MAX_RETRIES=8`,
`SAFE_COMMIT_MAX_BACKOFF_SLEEP=45`. So **network** work is bounded at roughly
480 s + one attempt (120+75+120) ≈ 13 min. Tonight the step reached **17.4 min** and was still
running, which is past that bound — meaning the time is in **local** index/commit work on a tree
carrying a ~50 MB hub blob, and no knob in the script bounds that.

I published "~14 min", then "~16 min" as the ceiling. Both were wrong for the same reason: I bounded
the step by its network budget while the expensive part is local. The correct statement is
**network ≤ ~13 min, local unbounded, total observed 17.4 min and rising**.

## Still open
`48237612512` (regen, head `4ff59832`) is 104 min in, `Commit updates` running since 07:04:59Z; hub
still `76170434`. `48236155786` is about to be cancelled by the cap I just raised — the raise does not
apply to a run already in flight, so the next scheduled audit-dashboard run is the first that can use it.
