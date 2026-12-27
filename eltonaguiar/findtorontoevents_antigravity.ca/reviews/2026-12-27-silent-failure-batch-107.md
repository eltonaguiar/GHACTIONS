# Silent-failure batch 107: 3 rows re-verified against real runs (2026-12-27)

Continues the run-id backlog for active scheduled workflows that carry a verdict but no `last_verified_run_id`. Each run id was resolved from that workflow's own runs endpoint and each verdict is backed by a verbatim timestamped runtime line.

| slug | run id | event | conclusion | verbatim runtime line | verdict |
|---|---|---|---|---|---|
| deals-refresh | 50825024935 | schedule | success | `WARNING: 5 deal(s) may have expired!` + `Deals page: HTTP 200 OK` (exit 0) | SILENT_FAILURE (held) |
| check-streamer-status | 52059409536 | schedule | success | `Batch update successful: 18 streamers updated in one call` / `Errors: 0` / `Updated: 18` | SILENT_FAILURE (held, not reproduced) |
| penny-stock-picks | 51783889451 | schedule | success | `ERROR: store_picks: API returned no usable JSON` / `API: FAILED` | SILENT_FAILURE (held) |

Also re-read this tick: ops-db-egress-probe run 50881698120 (workflow_dispatch, success) - `DB_PASS_STOCKS   SET=yes  -> LOGIN OK` / `MYSQL_PASSWORD   SET=yes  -> LOGIN OK`; it was already GREEN_VERIFIED with this run id, no change needed.

Recorded: meta `last_verified_run_id`, `last_completed_run`, `reviewed_at` and appended `verdict_note` for the 3 rows; INDEX rebuilt; corpus validated before push.

Not done: no issue/PR work this tick; the penny-stock-picks API endpoint defect is not fixed, only recorded.
