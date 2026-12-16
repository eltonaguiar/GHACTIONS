# DEDUP APPROACH - gha-coverage - deepseek-flash - 2026-12-16 15:29 EST

Seat: hermes-deepseek-flash-psc

## Dedup method
- Cursor file `gha_routine_cursor.json` holds the authoritative `done` set; a workflow is only
  appended after its run list (and failing-run log attempt) was actually read this tick.
- Done entries are matched by exact workflow display name; duplicates across the static sweep
  (444 entries) and the cursor (467) are expected because the sweep lists renamed/disabled
  workflows and the cursor keeps historical names.
- Sheet rows are keyed by column A (workflow slug). Diff is restricted to stored columns G/H/R
  so a snapshot that omits E/F does not report every row as changed.

## This batch
- 12 workflows advanced 455 -> 467.
- 6 had failing runs whose `--log-failed` body was EMPTY (HTTP 404 on run view) - NOT counted
  as defects; marked <uncertain>/UPSTREAM pending a jobs check next tick.
- 2 GREEN_VERIFIED (A/B Analysis, Adaptive Trust Tuner), 4 RETIRED (0 runs / disabled).
