# Review: obi-snapshot

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 48412215685 (#4398, schedule, main, 2026-12-09T21:42Z)
**Verdict: RED - every git strategy timed out, then the push failed**

## Correction to my earlier review
I reviewed #4397 (20:43Z, success) and marked this slug GREEN. #4398 an hour later failed, so the earlier verdict was true
of that run and is now stale. This review supersedes it for the current state.

## Evidence
    Initial desync jitter 8s (cap 12s) before commit/push
    === Push attempt 1/8 (budget 360s) ===
    ##[warning]rebase pull failed rc=124 after 75s (cap 75s): trying merge strategy
    ##[warning]merge pull failed rc=124 after 75s (cap 75s): trying blobless fetch + local rebase
    ##[warning]blobless fetch of origin/main failed after 120s (cap 120s)
    Push failed on attempt 2...
    ##[error]Process completed with exit code 1.

`rc=124` is the timeout exit code: the rebase hit its 75 s cap, the merge fallback hit its 75 s cap, and the blobless fetch
hit 120 s. Three independent strategies, 270 s of budget, all timing out against GitHub in a 9.1-minute run.

## Why it matters
The git operations could not reach the remote at all - this is the repo-size/network class the workflow's own comments
describe (`ubuntu-latest runners (.git is 37GB)`), not a logic bug. The workflow failed correctly; the OBI snapshot from
this hour was not published.

## Recommendation
1. The safe-push budget (360 s) is being consumed by three 75-120 s timeouts before the actual push is attempted. Order the
   strategies by cost (blobless fetch first) or cap the total.
2. If the 37GB history is the cause, a shallow/blobless fetch at checkout time (fetch-depth 1) would remove the need for any
   adaptive strategy here.
