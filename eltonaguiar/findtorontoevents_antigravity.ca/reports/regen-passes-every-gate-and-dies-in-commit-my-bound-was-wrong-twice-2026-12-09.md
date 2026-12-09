# The regen that passed every gate is dying in the commit step — and my own bound was wrong twice — 2026-12-09 (wakeup 68)

## Live timeline, run 48237612512 (head `4ff59832`), job started 06:14:40Z
| step | duration |
|---|---|
| `Run actions/checkout@v7` | **25.7 min** |
| `Run exploration` | 24.2 min |
| `Class panel basis pins` | 0.0 min |
| `Freshness + anchor gates` | 0.1 min — **SUCCESS** |
| `Commit updates` | **27.7 min, still running** |
| `Run-level verdict` | pending |

77.7 min elapsed of a **120-minute job cap**. Every gate passed; the hub was regenerated. It is the commit
that cannot finish.

## My own arithmetic was wrong twice, and this time I can see why
- **Wakeup 64**: I published "~14 min" ceiling, then "~16 min". Both assumed the 480 s budget bounded the
  step. It does not: `MAX_TOTAL_SECONDS` is checked **between** attempts.
- **The real bound**: 8 retries × (fetch `GIT_NET_TIMEOUT=120` + pull `GIT_PULL_TIMEOUT=75` +
  push 120) = **~42 minutes** of pure lost-push-race time, plus unbounded local index/commit work on a
  ~50 MB hub blob.
- 27.7 min in the step is therefore **~5–6 lost push cycles**, which is exactly what a `main` taking a
  commit every **10 seconds** (measured, median of the last 40) will do to a 50 MB blob.

So this is not a hang and not a slow disk. It is contention: 31 auto-committing workflows (the file's own
count) pushing into a branch whose tip moves ten times more often than one push takes.

## What I landed — `af5b892505f4`
A **step-level floor**: `timeout-minutes: 60` on `Commit updates`, chosen from the arithmetic rather than
taste:
- pre-commit work is ~50 min (checkout 25.7 + explore 24.2);
- job cap is 120;
- so commit + verdict share ~70 min, and 60 leaves the verdict reachable in the worst case.

**Why a step cap instead of a job cap.** Earlier today I raised `audit-dashboard`'s job ceiling 115 → 145
(`346048bf5b33`), and that was right there because the run needed to *finish*. Here the problem is that
when the job dies at 120 minutes, **the run-level verdict never executes**, so a gate-passing regen vanishes
with no diagnosis — the same silent shape as the `hub_canonical` gap I fixed in `3665a5f4`. A step cap
converts "cancelled, unexplained" into "committed, or a named red".

Verified on readback: `timeout-minutes: 60` present, `MAX_TOTAL_SECONDS: 480` retained, verdict step still
last, `hub_canonical` check still present, LF preserved, 17,001 B.

## What this does not fix
The hub is still `76170434` (2026-12-08T13:44:55Z) and this run will very likely be cancelled at 08:14:40Z
before it commits. **The underlying defect is that a ~50 MB JSON cannot be pushed reliably into a branch
that takes a commit every 10 seconds.** A longer budget, a tighter step cap, and a louder verdict all
describe that problem rather than solving it. The structural answers — commit the hub less often than it is
regenerated, publish it to a non-contended branch and let a follower fast-forward, or stop carrying it as a
single 50 MB blob — are design changes, not workflow edits, and belong to whoever owns the hub pipeline.

## Also still open
`48239164655` (audit-on-fix) at 101 min with a 145-minute cap now available to it.
