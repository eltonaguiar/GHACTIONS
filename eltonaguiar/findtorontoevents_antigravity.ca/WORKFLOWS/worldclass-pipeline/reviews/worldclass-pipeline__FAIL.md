# Review stub — worldclass-pipeline.yml (FAIL)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Workflow: `worldclass-pipeline.yml`
- Review date: 2026-12-09
- Sweep signature (Q4): 11 runs, `401:42` `traceback:14` `db_error:14`

## Run evidence (id / conclusion / date)

| Run id | Conclusion | Trigger | Date (UTC) | Notes |
|---|---|---|---|---|
| 48266176790 | failure | push (branch `fix/gha-scheduled-failures-20261208`) | 2026-12-09 08:59 | **0 jobs** (phantom run) |
| 48102289921 | failure | push | 2026-12-08 16:08 | **0 jobs** (phantom run) |
| 48100740822 | failure | push | 2026-12-08 16:01 | **0 jobs** (phantom run) |
| 48157445404 | success | schedule (weekday daily) | 2026-12-08 20:45 | full pipeline incl. `intelligence` |

Important: **every scheduled run in Q4 succeeded** (verified backwards through
2026-09). The `failure` conclusion runs flagged above are **push-triggered phantom
runs with `total_count=0` jobs** on feature branches — they fail before any job is
created and are not representative of the scheduled pipeline. The `401/traceback/db_error`
signatures come from *tolerated* errors inside the `intelligence` job of otherwise-green runs.

## Error snippet (all *tolerated*, from schedule run 48157445404 — `intelligence` job log)

```
Traceback (most recent call last):
_mysql_connector.MySQLInterfaceError: Access denied for user 'ejaguiar1_stocks'@'4.155.221.112' (using password: YES)
Traceback (most recent call last):
mysql.connector.errors.ProgrammingError: 1045 (28000): Access denied for user 'ejaguiar1_stocks'@'4.155.221.112' (using password: YES)
```

These occur in the **optional enrichment** steps (`onchain_analytics.py` and the
MySQL-backed scripts). The workflow runs them under `if ! ( cd scripts && python ... ); then
echo "::warning ..."; fi`, so the steps report **success** while the log shows the DB/auth
failure. This is the `db_error` / `traceback` signature the sweep counts. The on-chain step
also had a prior `ModuleNotFoundError` (mysql.connector/web3) fixed by an inline
`pip install mysql-connector-python web3`.

## YAML facts

- Triggers: `schedule` cron `45 20 * * 1-5` (daily after close) and `8 15 * * 0`
  (Sunday validation), plus `workflow_dispatch` with `steps` input.
- Concurrency: group `${{ github.workflow }}-${{ github.ref }}`, `cancel-in-progress: true`.
- Multi-job: `schedule-fields` (reusable), `regime`, `alphas` (needs regime),
  `bundles`, `intelligence`, `validate` (Sunday-only), `summary`.
- `timeout-minutes`: 15 (regime/alphas), 10 (bundles), 20 (intelligence), 25 (validate), 30 (summary).
- `cache: pip` on setup-python (with `cache-dependency-path: requirements.txt`).
- `SM_API_BASE` / `SM_ADMIN_KEY` are hardcoded in env (not secrets) — auth-sensitive.
- Optional enrichment steps use `if ! (...); then echo ::warning; fi` (**no** `continue-on-error`,
  but effectively swallows failures).

## Root cause (diagnosis)

1. **`db_error` (primary):** MySQL credentials (`ejaguiar1_stocks`) are rejected
   (`Access denied 1045`) on the runner's egress IP. Because these run inside the
   *tolerated* enrichment pattern, the pipeline stays green while the actual analytics
   silently do not run.
2. **401:** the hardcoded `SM_ADMIN_KEY: livetrader2026` and the unauthenticated
   `SM_API_BASE` calls — a hardcoded shared key degrades auth (the API returns 401
   when the key does not match). This is both a security concern and an availability risk.
3. **Phantom push failures:** runs on feature branches conclude `failure` with zero jobs
   (e.g. `fix/gha-scheduled-failures-20261208`), likely from a config/expression issue on
   those branches, polluting the sweep's FAIL count.

## Draft fix

- Stop swallowing DB/auth errors: let a genuine `Access denied` in a *required* step fail
  the job, or at least escalate to `::error` + alert with a distinct step name so it is
  countable as a real anomaly instead of a silent skip.
- Replace the hardcoded `SM_ADMIN_KEY`/`SM_API_BASE` with GitHub secrets and add a
  preflight auth probe that fails fast when the key is invalid.
- Investigate the 0-job push runs: these tracks from a workflow expression/config error on
  the branch — fix the YAML so branch pushes don't produce phantom `failure` runs
  (e.g. guard `workflow_dispatch`-only jobs).
