# Review stub — ab_analysis.yml (FAIL)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow: `ab_analysis.yml`
- Review date: 2026-12-09
- Sweep signature (Q4): 10 runs, `traceback:4` `db_error:4`

## Run evidence (id / conclusion / date)

| Run id | Conclusion | Trigger | Date (UTC) | Notes |
|---|---|---|---|---|
| 48265905736 | failure | push | 2026-12-09 08:57 | **0 jobs** (phantom run) |
| 48235971526 | success | schedule (daily 05:xx) | 2026-12-09 05:26 | contains tolerated db_error |
| 47993684430 | success | schedule | 2026-12-08 05:21 | — |
| 47755942891 | success | schedule | 2026-12-07 05:23 | — |

All **scheduled** runs in Q4 **succeeded**; the single `failure` listed is a
push-triggered phantom run (0 jobs). The `traceback`/`db_error` sweep signatures come
from **tolerated** step failures inside otherwise-green runs (`continue-on-error: true`).

## Error snippet (from schedule run 48235971526 — daily success run)

```
Traceback (most recent call last):
  packet.raise_for_error()
  File ".../pymysql/protocol.py", line 219, in raise_for_error
    raise errorclass(errno, errval, sqlstate=sqlstate)
pymysql.err.OperationalError: (1054, "Unknown column 'asset_class' in 'field list'")
...
ERROR: /home/runner/work/.../audit_dashboard/data/dashboard_data.json missing
```

## YAML facts

- Trigger: `schedule` cron `16 5 * * *` + `push` on `main` with path filter + `workflow_dispatch`.
- Concurrency: group `ab-analysis`, `cancel-in-progress: false`.
- `permissions: contents: write`.
- `timeout-minutes: 45`.
- Steps run under `continue-on-error: true` / `|| echo "..." non-fatal`:
  `zero_pnl_detector`, `ab_analysis`, `correlation_regime_sidecar`, `commodity_carry_momo`,
  `cot_fetcher_socrata` loop, `verify_system_pf`, `cot_step7_friction_adjusted_mc`.
- DB env built from secrets with fallbacks (`DB_STOCKS_HOST`, `DB_STOCKS_USER`,
  `MYSQL_PASSWORD`, `DB_PASS_STOCKS`, `DB_NAME_STOCKS`); `PYTHONUTF8=1`.

## Root cause (diagnosis)

1. **`db_error` (primary):** `pymysql.err.OperationalError: (1054, "Unknown column
   'asset_class' in 'field list'")` — a schema drift: the DB table used by the zero-PnL /
   verify steps no longer has `asset_class` (or the query references a column that was
   renamed/removed). The step tolerates it via `continue-on-error`, so the run stays green.
2. **`traceback`:** the same script's Python traceback surfaces in logs; because every
   analytic step is `continue-on-error`, the run never turns red, masking the failures.
3. **`dashboard_data.json missing`:** at least one consumer expects
   `audit_dashboard/data/dashboard_data.json` on disk, but ab_analysis checks out with
   `fetch-depth: 1` and doesn't generate/restore it.

## Draft fix

- Align the SQL queries with the current schema (`asset_class` column either restored
  in DB or dropped from the query). Add a schema preflight that fails fast on missing columns.
- Remove blanket `continue-on-error: true` from the *core* analytics steps; retain it only
  for genuinely optional enrichments, and make core failures surface as real red runs so
  `db_error`/tracebacks are not chronically hidden.
- Ensure `dashboard_data.json` is present (generate locally or fetch from the live site)
  before the steps that need it; treat its absence as an explicit error, not a silent skip.
