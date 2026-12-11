# auto-shutdown-monitor: the pnl backfill never connected; fixing it starved the monitor — VERIFIED (2026-12-11)

Two merged PRs, both verified from run logs. Found while adjudicating badge-only batch H.

## What was wrong

`auto-shutdown-monitor` run 48744203140 (schedule, 2026-12-11T08:22:11Z, conclusion success):

```
2026-12-11T08:23:04.0195131Z   File "/home/runner/work/.../tools/backfill_null_pnl.py", line 29, in connect
2026-12-11T08:23:04.0195758Z     return pymysql.connect(
2026-12-11T08:23:04.0196372Z TypeError: pymysql.connections.Connection() got multiple values for keyword argument 'connect_timeout'
2026-12-11T08:23:06.1855944Z closed_at backfill: 29118 rows
```

`tools/db_env.get_stocks_creds()` already returns `connect_timeout: 30` and `read_timeout: 60`;
`backfill_null_pnl.connect()` passed `connect_timeout=15` again. The step's
`| tail -5 || true` hid the traceback, so the daily pnl backfill had never connected since the
`get_stocks_creds()` migration and the badge stayed green.

## Fix 1 — PR #2122 (squash `c7ef8558`)

Override the timeouts inside the creds dict; replace `|| true` with a `::warning` annotation.
PR CI: all 13 checks green (`test (3.12)` included).

Verification — `workflow_dispatch` run [48780684928](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48780684928) on `c7ef8558`:

```
2026-12-11T12:25:22.0562511Z Found 10000 rows with NULL pnl_pct and valid entry/exit prices
2026-12-11T12:25:22.0562974Z Fixed: 9991 rows | Skipped (no valid prices): 7 | Sign violations: 2
2026-12-11T12:25:22.6313367Z closed_at backfill: 116 rows
2026-12-11T12:25:56.8200856Z ##[error]The operation was canceled.
```

## What that run exposed

The backfill took 8m19s of the monitor job's 10-minute `timeout-minutes`; step 7
`Run auto-shutdown monitor` was still `pending` when the job was cancelled. Working the backfill
meant the workflow stopped doing the thing it is named after.

## Fix 2 — PR #2133 (squash `290a4393`)

Split into `backfill-pnl` (20 min) and `monitor` (10 min) jobs; unchanged otherwise.

Verification — `workflow_dispatch` run [48784795109](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48784795109)
on main `363dd195`:

| job | result |
|---|---|
| `monitor` | success, 2026-12-11T12:41:58Z → 12:44:30Z (2m32s) |
| `backfill-pnl` | still `in_progress` when the monitor finished |

Monitor job log (job 149982254109):

```
2026-12-11T12:44:24.6855031Z Auto-Shutdown Monitor — 37 sources checked
2026-12-11T12:44:24.6855031Z Problems: 20
```

## Not claimed

- `HARD_STOP` still does not fail the job in the version I shipped; main `363dd195` already carries
  another seat's `::error` change for it, which I did not touch.
- `audit_bug_investigation.py` has the same duplicate-kwarg pattern (connect_timeout + read_timeout)
  and is still broken; it is not on any CI path, so it was left alone.
- The 10,000-row LIMIT means a backlog larger than one batch drains over several runs; each run's
  `Found 10000 rows` is the limit being hit, not a fixed workload.
