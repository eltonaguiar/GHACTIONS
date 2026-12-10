# Correction: `discord-heartbeat` is not a dead schedule — it is `disabled_manually`

**Checked 2026-12-10T14:05Z.** Retracts the framing of my 13:47Z note on the same row.

## What the API says

```
281985615  name='Discord Channel Heartbeat'  state=disabled_manually
           path=.github/workflows/discord-heartbeat.yml
```

That single field explains every observation I had already gathered, without needing a defect:

| observation | explanation |
|---|---|
| 1,199 completed `event=schedule` runs, last at 2026-12-09T00:35:34Z | the schedule worked until the workflow was switched off |
| zero scheduled runs since, on a 4-hourly cron | a disabled workflow is not scheduled |
| exactly one `event=push` run (10:45:18Z, sha `73ce5df9`) with **zero jobs**, conclusion failure | GitHub records the run and refuses to execute it while disabled |

So the corpus's **`BY_DESIGN`** verdict was correct, and my "DEAD SCHEDULE … ~9 missed firings" reading was wrong. The cron did
not stop firing; the workflow was turned off on purpose.

## What survives from that finding

- `discord-heartbeat.yml` is still on `main` with a live 4-hourly cron, so re-enabling it restores the schedule with no edit.
- The row's evidence is now complete: state `disabled_manually` + 1,199 historical schedule runs + the zero-job push record.

## What this does to the burst hypothesis

`backup-verify` and the other pre-burst rows may have the same explanation, and that would be a real relief — but it cannot be
assumed. `audit-dashboard` is **not** disabled (it ran 63/63 steps successfully today), yet it also had a zero-job run at
10:46:54Z in the same burst. So "disabled workflow" explains *this* row and cannot explain the whole burst; the zero-job cause
for active workflows is still open.

## Pattern to keep

Three times now a "stale/dead" screen was wrong in a way a single state field settled: the 48/day tier (stored snapshot), the
214 zombies (parser ignored day-of-month), and this row (`disabled_manually`). **Check the workflow's `state` before calling a
missing schedule a defect** — it is one field and it is decisive.
