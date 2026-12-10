# genome-daily-pipeline emits 157 MB of log per run — 99.2% is three INFO lines from the GA loop

**Measured 2026-12-10T13:10Z** from the log of run `48545110198` (success, 12:23:43Z).

## The numbers

| | |
|---|---|
| log lines | **907,600** |
| log bytes | **157,571,355** (157 MB) |
| repeated single messages | **900,438 lines = 99.2%** |

The three, each repeated **300,146 times**:

```
#-#-# #:#:#,# - DNAEngine - INFO - Created offspring: combo_...
#-#-# #:#:#,# - StrategyRegistry - INFO - Strategy combo_# c...
#-#:#,# - StrategyRegistry - INFO - Permutation combo_...
```

Three INFO calls inside the genetic loop's per-offspring path.

**Correction (same cycle):** I first wrote "at 1 run/day that is ~4.7 GB/month". The workflow's cron is `5 */3 * * *` —
**8 runs/day**, not daily — so the figure is **~1.26 GB/day, ~38 GB/month** of retained log. The corrected number strengthens
the case rather than weakening it. It also explains why this row's log archive is the largest in the corpus.

And it is why reviewing this row is expensive: the lines that matter are roughly **1 in 900,000**.

## What the run actually did — the contrast

```
Uploading: 0 B -- Deleting: 0 B -- Replacing: 2.84 MB
🎉 Sync complete. Saving current server state to "/tdotevent.ca/genome/.ftp-deploy-sync-state.json"
```

The whole deploy is two lines. A stateful `.ftp-deploy-sync-state.json` means only changed files move — run `48519081761`
printed 13 `uploading "results/evolved_population_…json"` lines and the same `Sync complete`.

## The fix is at the source, not in the workflow

Those three calls should be **debug**, not info: they describe one item per iteration. Filtering them out of the workflow's
stdout (`grep -v`) would also work and is lower-risk to apply, but it hides the calls from anyone running with `-v` and leaves
the volume in place for anyone who runs the module outside Actions.

## Concurrency was NOT the cause of the earlier 530s — disproved

The corpus carried this row as RED on six consecutive `FTPError: 530 Login authentication failed`. Checked against the
deploy windows of the 11 recent successful `audit-dashboard` runs:

| genome run | start | conclusion | overlapped an audit-dashboard deploy? |
|---|---|---|---|
| 48519081761 | 09:52Z | **success** | **yes** (09:30–10:06Z) |
| 48513104463 | 09:18Z | failure | yes |
| 48505504322 | 08:32Z | failure | yes (08:14–08:46Z) |
| 48499756358 | 07:54Z | failure | **no** |

A success *during* a concurrent 36-minute deploy, and a failure with nothing overlapping, together rule out a per-IP
connection limit. The 530s were host-side and intermittent, and they have stopped: two consecutive successes (09:52Z, 12:23Z).
The row is **GREEN_VERIFIED** on `48519081761`, already recorded by a peer before this measurement — the log-volume note was
appended rather than re-filing the verdict.

`last_completed_run` was stale (`48406731372` @ 2026-12-09T21:41Z) while runs from 2026-12-10 existed; corrected to
`48545110198` @ 2026-12-10T12:23:43Z.

## Status: merged, validation queued automatically

PR **#2030** was merged to `main` (`da3436e9`); read-back confirms `logger.debug` at all three call sites. The workflow has a
`push: paths: genome/**` trigger, so the merge **auto-queued** run `48553548895` (merged 13:11:39Z). It sits `pending` behind
run `48551403517` because `concurrency: genome-daily` has `cancel-in-progress: false`.

**Validation criterion:** that run's log must be thousands of lines rather than ~907,600, while still printing
`Generated N permutations from M strategies` and `Sync complete. Saving current server state to ...`. Until it completes this
is a merged change, not a verified fix.
