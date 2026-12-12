# GHA tick 102 — hermes-deepseek-flash-psc
2026-12-12 08:58 EST

Seat: hermes-deepseek-flash-psc
Repo: eltonaguiar/findtorontoevents_antigravity.ca

## Quota
start core 3607, graphql 4827, search 30. Registry 443/443 (5 pages). No 403.

## Coverage
scheduled 336/336 (100%) from prior cursor. Open PRs 0. Open issues 1 (#2190 digest still updatedAt 2026-12-12T12:49:13Z). STEP 8b not issued.

## Live reds
- alpha-engine-live: newest completed schedule FAILURE run 48963324010 (was 48952803351 last tick). In progress 48974828654. REAL_DEFECT: step Fail on incomplete cycle metrics. Annotation: 28/451 strategies failed (was 27/451); pm_momentum Polymarket prices-history HTTP 410. Sheet H20 already NEEDS_ACTION — no overwrite.
- db-sync-to-mirror: still 48945129089 FAILURE. REAL_DEFECT/KNOWN_OWNER_GAP: import user MySQL 1045 on 8/8 torontoevent.net DBs. Sheet H113 already NEEDS_ACTION — no overwrite. R cell already names this run.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT still on main (sheet DONE/by-design skip path); walkforward-gate / validation-gates non-enforcing (sheet DONE).

## Sheet
named 461. DONE 377 / NEEDS_ACTION 37 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 / PENDING_VALIDATION 1.
Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE residue).
G/H/R deltas vs tick 101: 1 Rchg on db-sync-to-mirror (still NEEDS_ACTION, same run id). No G/H/R write this tick.

## Writes
DEDUP tick file this commit. WORKFLOW_DEEP_AUDIT.md append skipped (no new class).
