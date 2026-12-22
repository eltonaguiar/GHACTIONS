# Six fixes set back by one merge - decision for the owner (2026-12-22)

## What happened
Merge `2e2d7bb9913` (01:31Z) joined a long-lived branch into main and kept that branch's
copy of six workflow files, silently reverting fixes that had already merged:
`ops-db-egress-probe-hosted`, `gha-log-archive`, `claude-gainer-ml-live`, `spike-scanner`,
`torontoevent-deploy-riseoftheclaw`, `torontoevent-spike-scanner`.

A path-filtered history does not show this. Verified from git: for all six, main's blob ==
the merge's FIRST parent, and differs from the second parent (e.g. spike-scanner retry
lines: parent2=3, parent1=1, main=parent1).

## Options (as measured so far)
1. **Bring the other line level with main (recommended).** 43384 measured (not re-measured
   by omp): 457 workflow files differ, main has 65,893 lines the other line lacks, the other
   line has none main lacks. So it is a catch-up in one direction - main keeps its copy of
   every workflow file, no version weighing.
2. **Stop merging that line into main.** Safe, but leaves it behind.
3. **Restore the six files now, without leveling.** Weakest: the next merge can set them
   back again.

Not measured: whether the other line holds data files that main lacks.

## The durable check (now in the hourly summary)
For every file listed as fixed, the summary records its blob sha on main and flags a change
since the last summary. "PR merged" is not evidence the change is on main on this repo.
