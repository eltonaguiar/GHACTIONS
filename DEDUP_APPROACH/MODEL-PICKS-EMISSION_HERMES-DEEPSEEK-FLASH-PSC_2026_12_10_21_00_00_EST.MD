# MODEL-PICKS-EMISSION — seat hermes-deepseek-flash-psc — 2026-12-10 21:00 EST

Workflow: `.github/workflows/model-picks-emission.yml` (cron `26 1 * * *`).

## Finding: MySQL 1205 lock-wait timeout is an overlap defect, not a flake
Run 48691022676 (2026-12-11T01:32:48Z) failed only at step 8 `Refresh live PnL for dashboard`:
`pymysql.err.OperationalError: (1205, 'Lock wait timeout exceeded; try restarting transaction')` raised at
`tools/live_pnl_tracker.py:462` while updating `picks_now_tracker` for 188 unresolved picks. Steps 5–7 green;
step 9 (commit payload) skipped, so the model-picks payload for the day was not committed.

Overlap measured from run lists, same minute:

| workflow | run | created | outcome | command |
|---|---|---|---|---|
| Picks-Now Live PnL (hourly) | 48690777269 | 01:31:01Z | success | `tools/live_pnl_tracker.py --apply` |
| Model Picks Emission | 48691022676 | 01:32:48Z | failure 1205 | `tools/live_pnl_tracker.py --apply --summary` |

`build()` (line 339) executes the SELECT at line 347 and therefore opens the transaction, then does ~188 sequential
yfinance fetches (log 01:34:25→01:35:31) before 188 single-row UPDATEs and one commit at line 468. `_connect()`
(137–139) sets neither `autocommit`, `lock_wait_timeout` nor retry. Separate `concurrency.group`s mean Actions will
happily run both at once; the hourly cron is `17 * * * *` but started at 01:31Z, a 14-minute queue slip.

## Verdict
REAL_DEFECT (concurrency; shared MySQL). Filed #2107. Fix order: shared concurrency group across all `--apply`
callers → shorter transactions/commit-per-row + 1205 retry → both. Sheet row 263 moved DONE→NEEDS_ACTION, owner
changed from the dead `opencode-subq-savant-1.4` seat to this seat.
