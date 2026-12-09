# Review stub — bt-backtest-trades-sync.yml

**Status:** SUSPECT — reviewed. **Verdict:** This is a **DRAFT** workflow (schedule Sunday 04:24 UTC). db_error signal identified in the Python sync; current schedules succeed.

## Trigger / config
- Triggers: `schedule` Sunday 04:24 UTC, `workflow_dispatch` (dry_run, tables inputs).
- Job `sync`: `ubuntu-latest`, `timeout-minutes: 180`. Name: "bt_backtest_trades cross-DB sync (DRAFT)".
- Permissions: none (defaults). Concurrency per-ref, cancel-in-progress **true**.
- Steps: install pymysql → preflight (compare MAX(id) both DBs, exits 0 if current) → incremental id-windowed sync (2,000-row batches, reconnect on OperationalError, refresh every 100k rows) → SESSION_SUMMARY via gateway (`|| echo unreachable`).

## Signal
- ~1 schedule-active run, ~7 min avg. Flagged `db_error:2`.

## Evidence
- Schedules (11/29, 12/06) success. Only current failure is shared branch push (run 48265985446).
- The `db_error` pattern maps to the sync's pymysql `OperationalError` reconnect handling (50webs drops long-lived server-side cursors; BATCH lowered to 2,000) — the script already reconnects and re-tries, so these are transient self-healed DB drops.

## Root cause
- Transient 50webs DB connection drops; handled by the reconnect/continue logic. Draft status means no production push is at risk.

## Recovered?
- Yes. No action. If enabling (rename to `.yml`), validate the `BACKTESTS_DB_*` secrets and run a dry-run first, per the file's own operator checklist.
