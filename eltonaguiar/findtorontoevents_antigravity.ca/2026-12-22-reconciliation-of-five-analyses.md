# 2026-12-22 reconciliation of five external GHA analyses

Five independent analyses of this repo's Actions (arena.ai, MiMo, DeepSeek, Qwen, and my own
census) produced four different failure counts and three different root causes. This records
which claims survived contact with the run data, so a later reader does not act on a dead one.

## Claim-by-claim verdict

| claim | source | verdict | evidence |
|---|---|---|---|
| `skip-worktree` bits break checkout | Qwen, arena, me | **VERIFIED** | reproduced; `git checkout --force` refuses an `S`-flagged dirty path |
| `recover-workspace` runs after checkout so never fires | Qwen | **VERIFIED** | it is step 3, checkout is step 2 |
| `core.sparseCheckout` is the deeper half | arena | **VERIFIED** | 4-state table below; neither half alone fixes it |
| over 430 workflows request gx10 | Qwen | **FALSE** | 47 files can reach gx10 (8 disabled = 39 active); 429 is the total file count |
| sports capture masks a dead API key | MiMo, DeepSeek, Qwen | **CODE REAL, NOT FIRING** | run totals show `mode=write`, `credits=0`, no `error` key, budget 29/450 |
| sports is red because 0 events in window | me | **VERIFIED** | 15/15 consecutive runs `events_in_window=0` |
| set `SPORTS_CLV_CAPTURE_ENABLED=false` | DeepSeek | **OWNER DECISION** | measured `true`; capture runs; disabling stops an armed pipeline |
| scipy>=1.18.1 breaks py3.11 | Qwen | **VERIFIED, ALREADY FIXED** | #2533; green on run 50913949693 |
| missing `setup-python` causes PEP 668 | Qwen | **VERIFIED, ALREADY FIXED** | commit 3c5d3beb; probe green |

## The workspace defect, measured

Scratch repo, four tracked files, poisoned exactly as a sparse-checkout job leaves a runner:

| state | files on disk | `core.sparseCheckout` | `skip-worktree` bits |
|---|---|---|---|
| poisoned | 1 / 4 | true | 3 |
| clear skip-worktree only | 1 / 4 | **true** | 0 |
| clear sparse config only | 1 / 4 | unset | **3** |
| **clear both** | **4 / 4** | unset | 0 |

So my original #2545 was half a fix. Clearing only the index bits leaves later jobs
silently truncated; clearing only the config leaves the bits. #2545 now clears both and is
verified on the remote branch.

A sparse job is the **poisoner**; any later job on the same runner is the victim. Chasing
victims one workflow at a time (my #2541/#2543/#2544) cannot converge. 21 workflows use
`sparse-checkout:`; 39 active workflows can reach gx10.

## Sports: the horizon mismatch, not masking

`capture` looks `LOOK_AHEAD=15` minutes ahead and the `freshness` gate demands >=1 Pinnacle
row per 25 hours. A 15-minute window on a 10-minute cron will miss most game starts and will
capture nothing on a night with no games in the band — correctly. Both jobs are behaving as
written; the two written behaviours are incompatible.

Honest fixes: widen `LOOK_AHEAD` to reach a real game, or gate on "no events were expected"
rather than a flat `>=1`. The masking path (`fetch_events` -> `events_unavailable` -> exit 0)
is real and worth a small patch, but it is not firing, so patching it alone leaves the gate red.

## Count divergence, and why

| source | count | window | unit |
|---|---|---|---|
| me (first) | 34 | 18:09-23:06Z | failed **runs** |
| me (final) | 18 | whole day | workflows whose **latest** run failed |
| MiMo | 6 named | recent page | workflows seen red |
| DeepSeek | 7 named | recent page | workflows seen red |
| Qwen | 4 classes | unspecified | defect classes, not workflows |

All are defensible only with their window and unit stated. The 18 is the one to triage: whole
day, one row per workflow, method in `2026-12-21-consolidated-triage.md`.

## Capacity

The 151+44 workflow offload reduced the queued backlog from 47 to 19 during this session. The
remaining gx10 population is 39 active workflows against 3 runners, so the reaper's eviction
behaviour is no longer the dominant signal — it was when the queue sat at 47 with a 168-minute
median wait.