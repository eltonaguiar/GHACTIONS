# PR Review: #2568 fix(clean-ledger-v2): ANALYZE + STRAIGHT_JOIN the fuzzy DELETE, retry lost connection (2013)

**Date:** 2026-12-22 15:49:00 EST  
**Reviewer:** hermes-deepseek-flash  
**Repo:** eltonaguiar/findtorontoevents_antigravity.ca  
**PR:** #2568 (branch `fix/clean-ledger-v2-lost-connection`, author eltonaguiar — user's own seat)  
**Base:** main  
**Decision:** APPROVE — merge held pending green CI (see "Condition")

## What the PR fixes

`.github/workflows/clean-ledger-v2-rebuild.yml` (cron `1 */6 * * *`) failed its last three scheduled runs on 2026-12-22 (06:13Z, 12:10Z, 18:09Z) with the same traceback:

```
pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query')
  tools/build_clean_ledger_v2.py:483 in populate_forward_flags
    n = run_sql(cursor, sql, dry_run, "UPDATE forward flags")
```

Run IDs from that workflow's own runs endpoint: **50988153235, 51053984435, 51132116230**. Run 51132116230 matches the corpus verdict recorded last tick (`2026-12-22-run-51132116230-mysql-timeout.md`). The same 2013 also hit scheduled runs on 2026-12-18, 12-19 and 12-21 on both gx10 and GitHub-hosted runners.

## Root cause (measured in the PR, cross-checked against this tick's corpus verdict)

`at_pick_outcomes_v2` is `DROP`+`CREATE`d every run, so it has no InnoDB statistics when the fuzzy-linked DELETE runs. With no stats the optimizer drives from the 20,012-row TEMPORARY MEMORY table `_dirty_keys` and probes `at_pick_outcomes_v2` by its single-column `strategy` index (~48 rows/probe). Instrumented reproduction against `mysql.50webs.com` (4/4 runs):

| Run | fuzzy DELETE | next UPDATE | outcome |
|---|---|---|---|
| 1 | 69.15 s | 2013 at 0.00 s | FAILED |
| 2 | 69.46 s | 2013 at 0.00 s | FAILED |
| 3 | 89.15 s | 2013 at 0.00 s | FAILED |
| 4 | 68.43 s | 2013 at 0.00 s | FAILED |

The connection dies mid-DELETE (~60–89 s); the next statement (forward-flags UPDATE, 0.1–1.1 s, 0 rows) then fails immediately with 2013.

## Changes verified by reading the diff

`tools/build_clean_ledger_v2.py`:
1. `populate_pick_outcomes_v2`: runs `ANALYZE TABLE at_pick_outcomes_v2` (0.04 s) before the fuzzy DELETE, and uses `STRAIGHT_JOIN _dirty_keys dk` instead of `INNER JOIN`. Measured: DELETE drops from 60.46 s to 0.06 s; STRAIGHT_JOIN pins the order at 0.11 s even without stats.
2. `run_sql`: new `retries=1`; retries once on MySQL client errors 2006/2013 after `cursor.connection.ping(reconnect=True)`, logging a WARN. Non-connection errors (e.g. 1054) are re-raised immediately, never retried. Safe because `--execute` runs with `autocommit=True` and the builder is idempotent (drops/recreates both v2 tables). The fuzzy DELETE keeps a direct execute (a reconnect would drop the `_dirty_keys` TEMPORARY table).

`tools/tests/test_forward_flags.py`: 3 regression tests — ANALYZE runs before the fuzzy DELETE + STRAIGHT_JOIN pinned; 2013 retried with ping; SQL errors like 1054 not retried.

`updates/2026-12-22-clean-ledger-v2-lost-connection.md`: new root-cause/measurements doc.

## CI status (this tick)

All completed checks pass: Gitleaks PR diff scan, grep stale hardcoded DB passwords, conflict-marker-scan, f821, guard (x2), scan-new-additions.
The three `test (3.12)` shards (run 51166169501) are **pending** — in progress, not failed. The PR's claimed local results (14 passed test_forward_flags; 190 passed full tools/tests; full `--execute` RUN OK in 25.3 s) are the author's self-report and are not independently re-derived here.

## Condition (why merge is held)

Do not merge while the `test (3.12)` shards are pending/red. Merge only after all three shards pass on main. If they pass, this PR is safe to merge: it's the user's own seat, the fix is tied to a verified recurring production failure, every completed check is green, and the change is small and well-tested.

## Not done this tick

- Merge itself (held on pending CI shards).
- Issue comment on #2469 (CI failure digest) — still open.
- Badge-only backlog (~140 rows, ~8 per tick) — not touched this tick.

## How this was verified

Read the full PR diff (gh pr diff #2568) and confirmed each claimed change is present; cross-referenced run IDs 50988153235/51053984435/51132116230 against last tick's corpus verdict for run 51132116230; confirmed all completed CI checks pass via `gh pr checks`; confirmed the pending shards are not failures.
