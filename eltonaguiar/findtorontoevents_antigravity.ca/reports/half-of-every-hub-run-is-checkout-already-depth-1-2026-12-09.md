# Half of every hub run is a git checkout — and it is already the "optimised" config — 2026-12-09 (wakeup 48)

## Why the hub is 13 hours stale even though the fix landed
The `strategy-exploration` job is ~51 minutes and I had assumed that was the regen. It is not. Measured
step timings from the run that validated the default-deny guard (`48231151786`, completed, 51 min):

| step | duration | share |
|---|---|---|
| `Run actions/checkout@v7` | **1,480 s = 24.7 min** | **48%** |
| `Run exploration` | 1,257 s = 21.0 min | 41% |
| Freshness + anchor gates | 6 s | <1% |
| Commit updates | 29 s | 1% |
| Run-level verdict (the step that failed) | 0 s | 0% |
| everything else | ~12 s | <1% |

**Almost half of every hub run is cloning the repository.** At two runs a day that is ~50 runner-minutes a
day spent on `git checkout`.

This is why the sequence looked pathological: the concurrency group does not cancel, so the 9.4 regen sat
`pending` for ~35 min waiting for mine, then spent another ~25 min in checkout before it could do any work.
The stale-hub window is checkout time plus queue time, not regeneration time.

## And it is already the optimised setting
The workflow's own header records the change, made today:

```
# 2026-12-09: widened from */6 (753m/window, 37.6m/run) to */12 and switched
# checkout from fetch-depth:0 (371k commits!) to fetch-depth:1 (only git:HEAD used).
- cron: '12 */12 * * *'
…
fetch-depth: 1
```

So `fetch-depth: 1` is **already in effect**, and checkout still takes 24.7 minutes. The depth change removed
history; what remains is the **working tree** — this repository is ~6 GB (`GET /repos` reports size
6,286,818 KB). Cloning the tree is the cost, not the commit graph.

## What I did not do
I did not change the checkout configuration. The remaining lever is a **sparse checkout** of only the paths
the exploration step reads, and that requires knowing the read set; guessing it would produce a run that
fails inside `Run exploration` with missing inputs, at 51 minutes a try, twice a day. A measured
recommendation is worth more than a blind optimisation on the workflow that owns the published hub.

## Recommendation, with the numbers that justify it
1. Enumerate the read set of `Run exploration` (its command and the paths it opens) — this is a bounded
   static analysis, not a guess.
2. Then `actions/checkout` with `sparse-checkout` over exactly those paths, plus the paths `Commit updates`
   writes.
3. Expected saving: up to ~24 min per run, i.e. ~48 min/day, and — more importantly — the hub's publish
   latency drops from ~51 min to ~26 min, which is the difference between "regenerates within the hour" and
   "looks frozen for three hours".

## Correction to my own suspicion this cycle
I was one step away from reporting this run as wedged at 59 minutes. It is not: 59 min is 51 min of normal
work plus the queue. The check that caught it was comparing the **same step's** duration in a completed run
(1,480 s) instead of comparing total run time to a number I remembered.
