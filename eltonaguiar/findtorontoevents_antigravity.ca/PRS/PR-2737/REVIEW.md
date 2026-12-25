# PR-2737 - fix(auto-shutdown): count TIME_EXIT closes in verdicts and diagnosis (#2620)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- State: **OPEN**, `mergeable=MERGEABLE`, `mergeStateStatus=CLEAN` (2026-12-25T01:0xZ)
- Branch: `fix/2620-time-exit-closed-statuses` @ `bb47abc5338dd5fcaea65c75efbe006e835d6f13`
- Change: 4 files, +270 / -71 - `tools/auto_shutdown_monitor.py`, `tools/real30.py`,
  `tests/test_auto_shutdown_monitor_drawdown.py`, `updates/2026-12-25-auto-shutdown-time-exit-closed-status.md`
- PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2737

## Decision: MERGE (approve) - not merged by this seat

Rule 6: the PR was opened outside this seat, so merging is the owner's call. The review is the
deliverable; the verdict is that nothing in the diff blocks a merge.

## Why it is right

The owner-decision summary on #2620 (Zephyr-GX10, 2026-12-24 23:40Z) recommends **option (a)** -
add `TIME_EXIT` to `CLOSED_STATUSES` - with a re-read of every verdict, and optionally (c), drop the
never-written `WON/WIN/LOSS`. This PR implements (a) exactly:

- `CLOSED_STATUSES` gains `"TIME_EXIT"`; one `_CLOSED_IN` now drives `DIAGNOSIS_SQL`, `STRATEGY_SQL`,
  `STATUS_SQL` and `OPEN_SQL`; #2638's report-only split (`DIAGNOSIS_ONLY_STATUSES`,
  `DIAGNOSIS_CLOSED_STATUSES`, `_DIAGNOSIS_CLOSED_IN`) is removed.
- (c) is not taken: `WON/WIN/LOSS` stay, documented as legacy labels the canonicalizer maps away
  (`tools/standardize_statuses.py`, `audit_trail/mysql_client.canonical_close_status`) with 0 live
  rows. That is a scope note, not a defect - it has no behaviour effect.
- `tools/real30.py` inverts its comparison correctly: the shipped pass is now TIME_EXIT-inclusive
  and the second pass removes TIME_EXIT. `py_compile` on the head version: OK.

## Premise re-measured independently

My own read-only census of `ejaguiar1_stocks.trading_picks` (aggregate `GROUP BY status`, no rows
read), 2026-12-25 01:2xZ:

```
TIME_EXIT 146,443 / TP_HIT 8,425 / LOST 7,049 / SL_HIT 4,379 / EXPIRED 2,545 / OPEN 2,310
WON / WIN / LOSS: 0 rows
```

This matches the PR body's census (146,428 TIME_EXIT at 00:40Z) within ordinary growth and confirms
both halves of the defect: TIME_EXIT is 85.6% of closed rows and the three legacy statuses are never
written.

## Checks on the head sha

14 checks: **13 SUCCESS, 1 SKIPPED** (`Gitleaks tree + recent commits scan`), including
`test (3.12, shard 1/3)`, `2/3`, `3/3`, `f821`, `guard`, `coverage ratchet (gating)`,
`interpreter sentinel (3.11)`, `Gitleaks PR diff scan`. No reviews yet.

## Test quality

The new tests are not constant assertions: `test_time_exit_is_a_closed_status_in_every_monitor_query`
parses the `status IN (...)` clause out of each query and compares it to `CLOSED_STATUSES`, and
`test_time_exit_closes_are_counted_in_verdict_and_diagnosis` drives `check_source()` /
`diagnose_source()` through a cursor that emulates the SQL status filter, so an omitted TIME_EXIT
makes TIME_EXIT rows vanish - the pre-fix behaviour - and the source reads NO_DATA.

## Not verified here

The PR's 47-source before/after verdict census (15 of 47 change; no source newly HARD_STOP) is
self-reported. A full `check_source` re-read needs the live DB and ~200 s per pass (issue #2620), so
I did not reproduce it this tick. The claim to watch at the next scheduled monitor run is exactly
"no source newly HARD_STOP".
