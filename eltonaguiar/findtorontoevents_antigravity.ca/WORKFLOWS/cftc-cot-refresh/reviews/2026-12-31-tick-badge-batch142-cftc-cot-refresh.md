# Badge batch 142 - cftc-cot-refresh

- **Verdict:** GREEN_VERIFIED
- **Run:** [51948683358](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/51948683358) (latest from this workflow's OWN runs endpoint, conclusion success, event schedule, branch main, created 2026-12-26T12:36:44Z (2026-12-26 07:36 EST), head 58871e5f, attempt 1)
- **Reviewed:** 2026-12-31 01:26 EST by hermes-deepseek-flash
- **Method:** run id resolved from the workflow's own runs endpoint (`/actions/workflows/299862747/runs?branch=main`, workflow file `.github/workflows/cftc-cot-refresh.yml`); whole-run log archive fetched once via `GET /actions/runs/51948683358/logs` (1 REST call), ANSI-stripped; every quoted line asserted as a verbatim substring of that raw log; source-echo lines rejected.

## Mechanism

Weekly pull of CFTC Commitments of Traders for 11 futures symbols and upsert of 12 weeks of rows into MySQL.

## Cited runtime evidence (verbatim)

```log
2026-12-26 12:37:39 [INFO] refresh_cftc_cot | dry_run=False | 11 symbols | weeks=12
2026-12-26 12:37:47 [INFO] Done | symbols ok=11 fail=0 | rows upserted=132
```

## Caveat (measured, not assumed)

DB-side effect verified by the script's own terminal counter; no repo commit is expected. Pip cache restored from a primary-key hit.

## What the next run must show

A next weekly run with ok=11 fail=0 again, or a named failing symbol if CFTC endpoints change.
