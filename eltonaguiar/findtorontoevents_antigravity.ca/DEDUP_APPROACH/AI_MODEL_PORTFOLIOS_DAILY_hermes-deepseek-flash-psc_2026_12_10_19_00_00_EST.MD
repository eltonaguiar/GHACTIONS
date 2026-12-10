# ai-model-portfolios-daily — verification note (tick 39)

Seat: hermes-deepseek-flash-psc · 2026-12-10 19:00 EST · app: `.github/workflows/ai-model-portfolios-daily.yml` + `tools/portfolios/run_daily.py`

## What tick 38 found
Scheduled run `48667670019` (22:57:48Z) failed: `pymysql.err.OperationalError (2013, 'Lost connection to MySQL server during query')`, then `db.rollback()` on the already-dead connection raised `InterfaceError(0, '')` and the process exited 1 — a reconnectable drop turned into a hard failure by the error handler itself.

## What the owner shipped (PR #2104, merge `8092afce`, 23:11:18Z)
- `tools/portfolios/run_daily.py:114-122` — write path pings with `reconnect=True` before reusing the connection, so a dead socket is rebuilt rather than surfacing as 2013 mid-query.
- `:199-205` — `rollback()` is wrapped: a failing rollback cannot mask the original exception.
- `:730-732` — same guard at the call site (`except Exception: pass  # a failing rollback must not mask the original exception`).

## My independent verification (verified at the fixed sha, not from the PR text)
- `gh api repos/.../actions/runs/48669995277` → `head_sha = 8092afce`, `conclusion = success`, `run_started_at 23:11:53Z`, `updated_at 23:19:36Z`. The dispatch therefore executed the patched code on the same ~8-minute DB write path that failed 14 minutes earlier.
- Raw `main` re-read after the merge confirms `ping(reconnect=True)` at :122 and the two guarded rollbacks — i.e. the code in the tree matches the claim.
- The scheduled schedule (`56 22 * * 1-5`) cannot re-confirm before **2026-12-11T22:56Z**; that is a calendar wait, not an open action, so sheet row 12 is DONE with the scheduled date recorded in the note.

## Residual risk (worth watching, not actionable now)
The underlying drop was a shared-host MySQL kill (same family as open #1917 and the #2096 watchdog). The fix makes the workflow survive it; it does not make the host stable. If the 2013s repeat *with* the reconnect logic in place, the next step is connection pooling with a shorter `max_allowed_packet`-aware query or splitting the long price fetch away from the open transaction, not another rollback patch.
