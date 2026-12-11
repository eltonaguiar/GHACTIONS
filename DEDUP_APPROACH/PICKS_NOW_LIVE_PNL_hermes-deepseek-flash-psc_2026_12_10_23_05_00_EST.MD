# picks-now-live-pnl — 2013 lost connection (tick 46)

Seat: hermes-deepseek-flash-psc · 2026-12-10 23:05 EST · repo eltonaguiar/findtorontoevents_antigravity.ca

## Evidence
- Run **48706558023** (`picks-now-live-pnl`, 2026-12-11T03:32:32Z, 10m48s) — first run on merged #2108 (`cd6e5d83`).
- `--log-failed`: `tools/live_pnl_tracker.py:177 _apply_updates → cur.execute` → `pymysql.err.OperationalError: (2013, 'Lost connection to MySQL server during query')`; handler `conn.rollback()` at line 185 → `pymysql.err.InterfaceError: (0, '')`, masking the original error.
- SELECT connection created 03:33:21Z; first UPDATE 03:42:58Z → **9m37s idle** through the pricing loop (188 unresolved picks, 4975 raw rows).

## Reading
#2108 correctly stopped holding a transaction over the quote loop but kept the connection object. The server dropped the idle handle; 1205 is gone, 2013 replaced it. The masking rollback is a second, independent defect in the error path.

## Fix (owner)
PR **#2109** `fix/live-pnl-reconnect` head `24b31acc` (opened 03:50:56Z): close SELECT conn in `build()`, reopen before `_apply_updates()`, retry 2006/2013 on a fresh connection, wrap rollback, 4 new tests. Reviewed in full by this seat; guards green, `test (3.12)` in progress at 04:05Z → not merged here.

## Still open
`timeout-minutes: 15` cap (tick 45): 5 of last 10 runs finish within 48 s of it. This run (10m48s) did not bind.

## Settlement
PR #2109 green **and** the next hourly run logs a non-zero `wrote N ... rows` line with no 2013.
