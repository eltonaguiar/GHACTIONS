# badge-only T190 - `schema-drift-audit`

- run: [49207991095](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49207991095)
- event: schedule created `2026-12-14T03:49:37Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T03:50:19.8301810Z WARNING: Baseline is empty (run --snapshot first). Nothing to compare.`
- supporting: `2026-12-14T03:50:19.7924586Z   DB_HOST: `
- supporting: `2026-12-14T03:50:19.7924806Z   DB_USER: `
- supporting: `2026-12-14T03:50:19.7887491Z ##[group]Run python tools/db_schema_snapshot.py --check`
- note: SILENT_FAILURE — issue #2317. Cron `40 3 * * *`, 211 runs total (last 30: 27 success / 3 failure). The step runs `python tools/db_schema_snapshot.py --check`; `_load_baseline()` prints the WARNING because tools/data/schema_baseline.json on main is the placeholder `{"generated_at": null, "db": "ejaguiar1_stocks", "tables": {}, ...}` unchanged since 2026-05-23 (commit 34463f11), and `cmd_diff()` returns 0 on an empty baseline before calling fetch_schema(). The step also receives empty DB_HOST/DB_USER (unset secrets) and only DB_PASS_STOCKS. Never compares anything; a real breaking drift cannot fail it. The working twin is schema-drift-watchdog.
- run id resolved from this workflow's own `schema-drift-audit.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
