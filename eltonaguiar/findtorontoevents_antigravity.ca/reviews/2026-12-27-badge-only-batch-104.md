# Badge-only batch 104: 8 rows re-verified against real runs (2026-12-27)

Rows that carried `GREEN_VERIFIED` with no `last_verified_run_id`. Each was re-checked by resolving
the latest completed successful run on main from **that workflow's own runs endpoint** (`gh run list
--workflow <path>`) and reading a verbatim timestamped runtime line from `gh run view <id> --log`.
Nothing was taken from a badge.

| slug | run id | event | conclusion | verbatim runtime line |
|---|---|---|---|---|
| asterdex-paper-trading | 52055701778 | schedule | success | `Pushed successfully on attempt 1` + `Upload complete` |
| audit-drift-telemetry | 52034222670 | schedule | success | `[data-source-health] binance_primary: OK 447ms HTTP 200` + `Artifact audit-drift-telemetry has been successfully uploaded! Final size is 4475 bytes` |
| audit-hourly-update | 52056492690 | schedule | success | `INFO wrote last-run marker: 2026-12-27T04:25:57.807014+00:00` + `Exit code: 0` + `Pushed successfully on attempt 1` |
| baby-strat-forward-paper | 52050989541 | schedule | success | `PAPER_COUNT=164` + `FW_TRADES_TOTAL: 17521` + `Pushed successfully on attempt 1` |
| ops-db-egress-probe | 50881698120 | workflow_dispatch | success | `LOGIN: OK` + `DB_PASS_STOCKS   SET=yes  -> LOGIN OK` + `MYSQL_PASSWORD   SET=yes  -> LOGIN OK` |
| rapid-validation-claudecode_feb152026 | 52056508193 | schedule | success | `Status: SUCCESS` + `Rapid Validation Engine - Run Complete` |
| sports-clv-closing-capture | 52056804648 | schedule | success | `"ok": true, "rows": 32, "min_rows": 1, "verdict": "fresh", "message": "32 row(s) in the last 25h (>= 1 required)"` |
| zero-job-run-guard | 52056747571 | schedule | success | `self-test OK: zero-job failure flagged, ordinary failure not, cap honoured` |

Notes:

- `ops-db-egress-probe` is `workflow_dispatch`-only (its yml has no `schedule` trigger), so the
  latest dispatch on main (2026-12-21) is the right evidence; it also printed
  `user=ejaguiar1_stocks host=mysql.50webs.com schema=ejaguiar1_stocks  password_present=True`.
  Its `runtime_verified` was false before this batch; now true.
- `rapid-validation-CLAUDECODE_Feb152026.yml` is case-mismatched with the slug
  `rapid-validation-claudecode_feb152026`; the slug maps to that file case-insensitively. Its run
  history also has a failure at 2026-12-26T16:23:18Z, so the row is green on the latest run, not
  on every run.
- `sports-clv-closing-capture` had `run_json` run 49917622376 (2026-12-16) as its only prior
  evidence; the freshness report now shows 32 Pinnacle rows in the last 25h.

Verdicts: all 8 stay `GREEN_VERIFIED` (confirmed with a run id + runtime line);
`runtime_verified` true and `last_verified_run_id` recorded in each `meta.json`; `last_completed_run`
refreshed to the verified run.
