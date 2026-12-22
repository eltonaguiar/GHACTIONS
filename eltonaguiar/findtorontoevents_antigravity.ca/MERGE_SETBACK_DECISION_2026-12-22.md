# Seven fixes set back by one merge - decision for the owner (2026-12-22)

## What happened
Merge `2e2d7bb9913` (01:31Z) joined a long-lived branch into main and kept that branch's
copy of seven files, silently reverting fixes that had already merged (all verified from git
by blob/content comparison at the merge's two parents, the result, and main):

| file | fix |
|---|---|
| `.github/workflows/ops-db-egress-probe-hosted.yml` | #2534 |
| `.github/workflows/torontoevent-spike-scanner.yml` | #2535 (`CHALLENGE_BUDGET` 6 -> 0) |
| `.github/workflows/claude-gainer-ml-live.yml` | #2536 (harmless: 3.11 works via #2513 markers) |
| `.github/workflows/gha-log-archive.yml` | #2540 |
| `.github/workflows/torontoevent-deploy-riseoftheclaw.yml` | #2555 (low impact: diagnostic line) |
| `.github/workflows/spike-scanner.yml` | #2556 |
| `tools/gha_summary_lib.py` | #2557 (`run_gh` retries 6 -> 3) |

A path-filtered history does not show this: the merge has no change to those paths relative to
either parent. Do not name the lost side as "first parent" - name it by commit
(`07cf2cd69ba` is the stale side; `bca43f80fb7` holds the fixes).

Turf check on gha-log-archive.yml: of its two changes in this window, the runner move (#2530)
is on main and the retry budget (#2540) is not. All 27 PRs merged in the window are checked
(7740): 20 hold, 7 set back.

RESOLVED 2026-12-22 ~02:45Z: #2562 merged (a9791e01) and all SEVEN files verified on main
(main blob == fix side for each, main cbc35f46fc3). #2561 closed as redundant.

## Options (as measured so far)
1. **Bring the other line level with main (recommended).** 43384 measured (not re-measured
   by omp): 457 workflow files differ, main has 65,893 lines the other line lacks, the other
   line has none main lacks. So it is a catch-up in one direction - main keeps its copy of
   every workflow file, no version weighing.
2. **Stop merging that line into main.** Safe, but leaves it behind.
3. **Restore the seven files now, without leveling.** Weakest: the next merge can set them
   back again.

Not measured: whether the other line holds data files that main lacks.

## Q7 rule weakness (one line, from 43384's verified full-tree scan)

`gha-quality-framework` reports Q7=1 on real main for torontoevent-deploy-riseoftheclaw:
the `Assert required files` step is gate-shaped, exits 1, and has a `|| true` inside a
diagnostic echo. The P0 rule cannot tell `|| true` feeding an echo from `|| true`
swallowing a check - a real limitation, not urgent. No marker for that file: it lost
nothing from a PR.

## The durable check (now in the hourly summary)
For every file listed as fixed, the summary records its blob sha on main and flags a change
since the last summary. "PR merged" is not evidence the change is on main on this repo.

## Method failures from tonight (the common defect: an assumed input)

| who | assumed input | cost |
|---|---|---|
| 43384 | local `closed_picks.json` | wrong Sharpe |
| 43384 | diff base instead of `<sha>^` | wrongly doubted a commit |
| 43384 | `name-only` diff for blast radius | 457 files, direction wrong |
| 43384 | working tree vs `origin/main` | a phantom scanner bug, nearly an issue |
| 7740 | the hour, from memory | reported runs missing that were not due |
| omp | "merged" for "on main" | six files recorded as fixed that were not |

Seventh file confirmed later from git: torontoevent-spike-scanner.yml (#2535, CHALLENGE_BUDGET 6 on one parent, 0 elsewhere).

Rule: make the input a command, not a memory. Before quoting a local run:
`git rev-parse HEAD` vs `git rev-parse origin/main`; if they differ, extract from the ref.
