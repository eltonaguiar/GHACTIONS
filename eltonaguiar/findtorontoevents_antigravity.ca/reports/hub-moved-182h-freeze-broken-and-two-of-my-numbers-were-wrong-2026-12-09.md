# The hub moved — and two of my own numbers were wrong about why — 2026-12-09 (wakeup 78)

## The freeze is broken
Run `48252801810` completed **success** in 21 minutes and the hub advanced:

| | |
|---|---|
| hub commit | `39bfdf3e` at **2026-12-09T07:55:44Z** |
| `generated_at` inside the file | **2026-12-09T07:54:14.659395+00:00** |
| previous | `76170434` at 2026-12-08T13:44:55Z — **18.2 h stale** |

Step timings: checkout 0.4 min, exploration 17.9 min, gates 0.1 min, **commit 0.8 min**, verdict 0.0 min.
Three earlier attempts had each spent 27–33 min in that same commit step.

## Correction 1 — my compact change was NOT in this run
I checked `compare/2b45eea5...d7ab8998` and read "ahead 9" as *the run includes my fix*. Wrong direction:
`ahead_by` counts commits in the **second** ref that the first lacks, so `2b45eea5` is an **ancestor** of
`d7ab8998`. The run predates my compact commit.

Confirmed on the artifact: `strategies_hub.json` is still pretty-printed (`\n  "` indentation) at
**50,318,917 B**, up 1.3% from 49,697,546 — the data grew, nothing compacted.

## Correction 2 — a push carries the DELTA, not the file
I have been saying "52.6 MB pushed per regen". Git does not push the file; it pushes changed content. The two
commits side by side:

| commit | files | additions | deletions | total line changes | commit step |
|---|---|---|---|---|---|
| `39bfdf3e` (07:55, this run) | 15 | 23,032 | 3,522 | **26,554** | **0.8 min** |
| `b40a1cd0` (06:14, autostash run) | 21 | 563,245 | 242,356 | **805,601** | minutes |

`all_trades.json` accounts for 540,366 of the 805,601 in the second one. The hub's own delta in the fast run
was +21,652/−2,577 — most of its 50 MB was unchanged.

**So the previous 27–33 minute commits were not caused by the hub being 50 MB.** They were caused by
`--autostash` pulling the whole rewritten `all_trades.json` (46 MB, +430,408 lines) into the commit on every
lost push race — the mechanism I found and fixed at `23ae5056`. This run is the control case: same hub size,
no sidecar rewrite, 48-second commit.

## What this validates, and what it does not
- **Validated by evidence:** a regen commit is fast when its delta is small. The long commits tracked
  whole-file sidecar rewrites, not hub size.
- **Not yet validated:** `23ae5056` (autostash reset) and `d7ab8998` (compact writes). Both landed *after*
  this run's checkout (`bff1f14c` and `f24521d5` too). The next regen is the first that carries them.
- **Revised expectation for `d7ab8998`:** it will shrink each stored blob (repo growth) and the working-tree
  size, but it will **not** materially shorten a commit, because deltas were already small. I over-claimed
  its effect on push time.

## Live state
Hub fresh at 07:54Z. Ledger manifest still carries the pre-fix hashes (the `--refresh-manifest` wiring is in
`bff1f14c`, also after this run's checkout).
