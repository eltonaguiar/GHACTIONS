# Badge-only batch 105: 8 rows re-verified against real runs (2026-12-27)

Rows that carried `GREEN_VERIFIED` with no `last_verified_run_id`. Each was re-checked by resolving
the latest completed successful run on main from **that workflow's own runs endpoint**
(`/actions/workflows/<file>/runs?branch=main&status=success`) and reading a verbatim timestamped
runtime line from the run's log archive (`/actions/runs/<id>/logs`). Nothing was taken from a badge.

| slug | run id | event | conclusion | verbatim runtime line |
|---|---|---|---|---|
| bestiejob-page-qa | 49588443623 | push | success | `8 passed (3.1s)` |
| beta-portfolio-refresh | 46591557410 | schedule | success | `wrote .../audit_dashboard/data/beta_portfolio_status.json + Pushed successfully on attempt 1` |
| blacklist-reconciler | 52056357881 | schedule | success | `source-reversion-guard: OK ... + NO_LIVE_DATA 10/32 + Pushed successfully on attempt 1` |
| breakout-arena | 52059278858 | schedule | success | `[Approach-B] Dashboard written: 0 active, 44 closed, equity=$9961.77, WR=0.0% + No changes to commit` |
| bt-backtest-trades-sync | 52056780159 | schedule | success | `[bt_backtest_trades] DONE — 2501275 rows in 477s (final_id=41134335)` |
| cftc-cot-refresh | 51948683358 | schedule | success | `2026-12-26 12:37:47 [INFO] Done | symbols ok=11 fail=0 | rows upserted=132` |
| ci | 52058308234 | push | success | `BUILD OK: required pages parse and every payload outside the baseline is strict JSON` |
| ci-tests | 52056087445 | schedule | success | `103 passed in 0.61s` |

Notes:

- Every run listed is the newest run on main for its workflow (checked without the status filter too);
  no later run has failed since.
- `beta-portfolio-refresh` is monthly (1st): its evidence run is 2026-12-01 and there is no newer run.
  The 2026-12-09 zero-job storm was a conflicted branch (`fix/forward-trackers-20261209`), not this file on main.
- `bestiejob-page-qa` is push/PR-triggered only (no cron); its newest main run is 2026-12-15.
- `breakout-arena` ran its three scanners correctly (Approach B dashboard written, 44 closed, 0 active) and
  the commit step reported `No changes to commit`; green here is not evidence of new pick output.
- `blacklist-reconciler` re-gated at `NO_LIVE_DATA 10/32` (31%), under the 50% vacuous threshold.
- `ci-tests`: the quoted line is from the 3.11 interpreter-sentinel job; the 3.12 shard jobs also uploaded
  coverage artifacts.
- `ci`: an identical-looking `BUILD OK` line at 04:43:56.98 is the gate source echoed into the log (`print(...)`)
  and was rejected; the cited 04:43:57.43 line is the runtime output.
