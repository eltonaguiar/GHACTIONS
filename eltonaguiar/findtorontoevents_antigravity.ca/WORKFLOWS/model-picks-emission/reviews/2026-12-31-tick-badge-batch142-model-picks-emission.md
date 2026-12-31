# Badge batch 142 - model-picks-emission

- **Verdict:** RED
- **Run:** [52878646984](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52878646984) (latest from this workflow's OWN runs endpoint, conclusion failure, event schedule, branch main, created 2026-12-31T01:26:57Z (2026-12-30 20:26 EST), head e1256f25, attempt 3)
- **Reviewed:** 2026-12-31 01:26 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/418814197/runs?branch=main`, workflow file `.github/workflows/model-picks-emission.yml`); whole-run log archive fetched once via `GET /actions/runs/52878646984/logs` (1 REST call), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Daily emission of finpredict-v4 tactical picks, merge into the shared picks file, then save picks to MySQL.

## Cited runtime evidence (verbatim)

```log
✅ Wrote 3 picks -> /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/picks_now_model_finpredict_v4.json
[merge_model_picks] merged 0 new picks, skipped 3 duplicates (no write needed)
pymysql.err.OperationalError: (1045, "Access denied for user 'ejaguiar1_stocks'@'20.120.221.197' (using password: YES)")
##[error]Process completed with exit code 1.
```

## Caveat (measured, not assumed)

Run is attempt 3 (re-runs) and failed in `tools/save_picks_to_db.py`: MySQL 1045 access denied for the runner's rotating IP (20.120.221.197), the known infra defect tracked as #1917 - not a defect of this workflow's code. The 3 emitted picks were all duplicates of existing ones, so the DB write that failed would have written nothing new; the file side still wrote.

## What the next run must show

The DB leg succeeds once #1917's IP-allowlisting/credential fix lands, or the workflow stops hard-failing when the DB save fails after an all-duplicates merge.
