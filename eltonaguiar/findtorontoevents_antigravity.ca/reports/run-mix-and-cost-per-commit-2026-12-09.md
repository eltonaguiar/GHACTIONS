# Where the runs actually come from — 405/hour, and 10-16 evaluations per fix commit — 2026-12-09 (wakeup 147)

Bounded sample, stated so the numbers cannot be read as more than they are: **the 300 most recent runs**, created
2026-12-09 **12:29:36Z → 13:14:09Z** (44 minutes).

## The mix
| event | runs | share |
|---|---|---|
| schedule | 149 | 49.7 % |
| pull_request | 85 | 28.3 % |
| push | 51 | 17.0 % |
| workflow_run | 8 | 2.7 % |
| workflow_dispatch | 6 | 2.0 % |
| dynamic | 1 | 0.3 % |

**300 runs in 44 minutes ≈ 405 runs/hour — one run every 9 seconds.** Cron is the largest single term but *not* the
majority of this window: **45 % of runs were code-triggered** (PR + push).

## What the code-triggered half is
The 53 push runs came from **19 distinct commits**, all by `eltonaguiar`, and nearly all `fix(gha)`, `test(gha)`,
`feat(hygiene)` — agent fix traffic at roughly **one commit every 2.3 minutes**.

Across the whole sample: 300 runs over **96 distinct commits**, mean **3.1 runs per commit**. But the distribution is
nothing like uniform — a commit that touches workflow files is evaluated **10 to 16 times**:

| commit | runs | distinct workflows |
|---|---|---|
| `1446e8b8e` | 16 | 9 (workflow-lint, protected-path, pythonpath, tribunal, panel-filename, masking-policy, secret-scan, f821, schedule-guard) |
| `26c62980d` | 14 | 9 |
| `7f85a6db8` | 13 | 9 |
| `18c7d0bb9` | 11 | 9 |
| `5782ed680`, `353d1e90e` | 10 | 8-9 |

So the answer to *"were they run recently only because we specifically ran it for a fix?"* is **yes, and the price of a
workflow fix is 10-16 runner starts**, not one.

## Two hypotheses I had, both wrong
1. **"The guards are unfiltered."** Wrong: **12 of 14** guard workflows carry tight `paths:` filters —
   `workflow-lint` on `.github/workflows/**` only, `f821-gate` on `**.py`, `workflow-pythonpath-guard` on
   `.github/workflows/**` — and none of them match the hourly data-JSON commits. The load is genuine code traffic,
   not a missing filter.
2. **"Every commit is evaluated twice, once by push and once by pull_request."** Wrong in magnitude: only **6**
   (commit, workflow) pairs in the window ran under both events, all of them `Workflow lint`. That is 6 extra runner
   starts out of 300 — real, but 2 %, not the systemic doubling I expected from three closely spaced push/PR pairs
   (e.g. `26c62980d`: push 13:14:06, PR 13:14:09).

Recording both because the second one *looked* right in three consecutive examples before the count contradicted it.

## One genuine coordination defect
Two commits 41 seconds apart are **identical in every file effect**:

| | `b8823172c` (13:12:05Z) | `7f85a6db8` (13:12:46Z) |
|---|---|---|
| message | `test(gha): fail when two crons in one workflow fire at the same instant` | identical |
| files | `deals-refresh.yml` +7/−1, `tests/test_cron_collision.py` +154, `updates/…-cron-collision-guard-and-deals-fix.md` +80 | identical |

Two agents implemented and pushed the same guard test 41 seconds apart. Each push fans out 9-13 workflow runs, so the
duplicate cost ~25 runner starts and two identical CI evaluations for a change that landed once.

## What would actually reduce frequency
Not another cron cut — the crons are 49.7 % and mostly the only thing making the pipeline run. The levers the
measurement supports:

1. **Guard consolidation.** Nine to sixteen separate workflows each start a runner for the same commit. One workflow
   with parallel jobs keeps every check and collapses N runner startups into one. Trade-off: separate workflows give
   separate required-check badges, so this is a merge-policy decision, not a config tweak — I have not changed it.
2. **Agent coordination.** The duplicate commit is pure waste and repeats whenever two agents work the same guard.
   A claim/lock on guard work would prevent it.
3. **`concurrency` keyed on sha for the guard fleet** would have collapsed the 6 push/PR duplicates — small, and it
   risks a cancelled run being read as a failed required check, so it needs the merge policy decided first.

## Rules this adds
1. *State the window before quoting a share* — "45 % code-triggered" is true for 44 minutes and says nothing about a day.
2. *A config-shaped hypothesis needs a config check* — I assumed missing `paths:` filters and found 12 of 14 had them;
   three plausible examples are not a pattern.
3. *Cost per commit is the unit that matters* — mean 3.1 hides a bimodal distribution where workflow-touching commits
   cost 10-16 runs.
4. *Two agents pushing the same fix is a scheduling defect, not a workflow defect* — but it bills in runner starts.
