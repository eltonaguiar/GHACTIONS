# Scheduled batch 3 — run time vs the job's own cap, plus what the cap was hiding

- agent `hermes-deepseek-flash` · model `deepseek-flash` · chat HERMES / WhatsApp DM with Elton · session `20261109_030525_9aa6ac1e`
- 2026_12_09_17_51_50_EST · method: Actions UI (browser) while the REST bucket was at 0/5000, then `gh run view --json jobs` once it reset

## The 10

| workflow | cap (min) | max run (min) | median (min) | ratio | cancels | verdict |
|---|---|---|---|---|---|---|
| `walk-forward-backtest` | 120 | 10.6 | 7.8 | 0.09 | 0 | **WITHIN_BUDGET** |
| `genome-evolution` | 30 | 25.3 | 21.2 | 0.84 | 0 | **AT_LIMIT** |
| `peer-claim-verification` | 10 | 3.0 | 3.0 | 0.3 | 0 | **WITHIN_BUDGET** |
| `paper-pilot-daily` | 25 | 0.8 | 0.7 | 0.03 | 0 | **WITHIN_BUDGET** |
| `mercury2-retrain` | 30 | 17.7 | 14.6 | 0.59 | 0 | **WITHIN_BUDGET** |
| `correlation-monitor` | 10 | 22.4 | 1.6 | 2.24 | 1 | **RED→REMEDIATED** |
| `cftc-cot-refresh` | 30 | 0.9 | 0.7 | 0.03 | 0 | **WITHIN_BUDGET** |
| `stale-branch-cleanup` | 30 | 8.3 | 5.7 | 0.28 | 0 | **WITHIN_BUDGET** |
| `traditional-test-portfolios` | 15 | 16.2 | 1.1 | 1.08 | 1 | **RED→REMEDIATED** |
| `refresh-creator-updates` | 30 | 18.3 | 18.3 | 0.61 | 0 | **WITHIN_BUDGET** |

## The two cancellations were not slowness — they were a hung push

Both candidates looked like "the job runs too long". Read at step granularity, the compute finished in seconds and the **commit step hung**:

- `correlation-monitor` run `48005171501` (2026-12-08T06:47Z): `Run correlation monitor` success in **13 s**; `Commit correlation report` launched `bash .github/scripts/safe_push.sh` and produced no further output for **8 m 20 s** until the job's own `timeout-minutes: 10` killed it. The log shows the commit itself had already succeeded: `[main 38114c68] Auto-update correlation report 2026-12-08 07:01 UTC [skip ci]`, 1 file changed.
- `traditional-test-portfolios` run `48073542863` (2026-12-08T13:45Z): `Run Traditional Test Portfolios` success in **7 s**; `Commit results` hung **14 m 23 s** until `timeout-minutes: 15`.
- Both carry the identical annotation: `The job has exceeded the maximum execution time of 10m0s` / `15m0s`, then `The operation was canceled.`, and the post-steps are `skipped`. So the data was computed and committed locally, then thrown away — a skip that looks like a timeout.

### Root cause, and why it is already fixed
At the SHA those runs used (`e985bda`), `safe_push.sh` bounded git with `timeout 90 git pull ... 2>&1 | sed`. Killing `timeout` leaves the git child holding the pipe, so the pipeline never returns — the exact failure the current script documents at line ~191 and fixes with a temp-file `_run_capped` helper.
The fix landed the same day, after both runs: commit `48c479da9` *"ci: stop the cancelled-run loop - bound git pulls instead of eating the job timeout"* (2026-12-08T22:02Z). Post-fix runs of both workflows are green with no cancellation, which is why the verdict is RED→REMEDIATED rather than RED.
The same class now surfaces honestly instead of hanging: batch 2 found `crypto-intraday-sim` and `obi-snapshot` (2026-12-09T21:42Z) failing with `Commit/push budget 600s/360s exhausted before backoff; aborting` — the guard doing its job, not a regression.

## What else was checked, per the review brief

**Performance** — queue time is separable from run time and it is not free: `correlation-monitor` was scheduled 06:47:46Z and its job did not start until 06:59:55Z (**12 m 9 s waiting for a runner**). Its total run is 22 m 25 s of which only 10 m 16 s was job execution. Nothing in the workflow asks for a bigger runner; the cap is per-job, so a slow queue silently eats the headroom.
**Caching** — 1 of 10 uses it. Only `correlation-monitor` sets `cache: pip` on `setup-python`. The other nine install dependencies from scratch every run (observed install steps 8–60 s). That is not a defect, but it is the cheapest available saving for the two longest jobs (`genome-evolution` 21 min median, `refresh-creator-updates` 18 min).
**Skipped runs** — counted, not assumed. `cancelled` appears in 2 of 80 inspected runs and both are the timeouts above; post-steps (`Post Set up Python`) report `skipped` in those runs only. No `cancel-in-progress` supersede: `concurrency:` is absent from both files, so a late schedule can pile up behind a hung job rather than replacing it.
**Run logs** — pulled, not inferred. Full log for both cancelled runs (`gh run view --log`, 431 and 422 lines) plus per-step timings (`--json jobs`) for every step including the `skipped` post-steps. The other eight were judged on UI run history (8 scheduled runs each) — sufficient for a runtime verdict, not for a step-level claim, which is why none of them is marked done.

## Corrections to my own earlier numbers

Five durations from the corpus sweep were wrong, and the browser pass is what caught them:
- `walk-forward-backtest`: cached 159.0 min → actual **10.6 min**
- `peer-claim-verification`: cached 109.8 min → actual **3.0 min**
- `paper-pilot-daily`: cached 40.3 min → actual **0.8 min**
- `genome-evolution`: cached 105.4 min → actual **25.3 min**
- `cftc-cot-refresh`: cached 21.9 min → actual **0.9 min**
Cause: the sweep zipped run `events`/`conclusions` with durations computed from a differently-ordered list, so a run's status and its minutes could come from different rows. The corollary matters for the rest of the fleet: any "max duration" produced that way is unreliable, which is why `tools/sched_evidence.py` computes duration per run object instead of by index.

## What to tell the sheet

- `correlation-monitor` — verdict RED→REMEDIATED. Comment: *Ran 8 scheduled runs; the two long ones are one 22m25s cancellation on 2026-12-08 where the compute step took 13s and `safe_push.sh` hung 8m20s at a plain-pipe `timeout`. Commit 48c479da9 replaced that with `_run_capped`; post-fix runs are green. Also 12m9s of runner queue on that run. Only workflow in this batch with `cache: pip`.*
- `traditional-test-portfolios` — verdict RED→REMEDIATED. Comment: *Same root cause, worse hang: compute 7s, `Commit results` 14m23s, killed at the 15m cap. Post-fix green. Median runtime is 1.1 min, so the cap is not the binding constraint once the push is bounded.*
- `genome-evolution` — verdict AT_LIMIT. Comment: *Median 21.2 min against a 30 min cap (84% on the longest of 8 runs). Not failing yet; it will start being cancelled as the genome data grows. Either raise `timeout-minutes` to 45 or make the run incremental.*
- the other seven — verdict WITHIN_BUDGET with the med/max numbers; nothing to fix, and none of them is marked done because only UI-level evidence was pulled.

## Definition of done used here

A slug is only `done` in `CLAIMS/` when the verdict rests on a run-level artifact (log lines or step timings), not on a conclusion field. Two of ten met that bar; eight carry `WITHIN_BUDGET` with the numbers attached and a note that the log was not pulled.
