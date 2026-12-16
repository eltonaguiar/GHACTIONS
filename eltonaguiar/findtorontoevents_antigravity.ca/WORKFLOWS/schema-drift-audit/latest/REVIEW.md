# schema-drift-audit — RED

- **Review:** 2026-12-16 04:15Z (automated fleet review, Hermes cron)
- **Run:** 49712153387 — failure — schedule on main — 2026-12-16T03:41:53Z
- **URL:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49712153387
- **Verdict:** RED — empty committed baseline (tables {}) + DB_HOST/DB_USER secrets unset in the workflow env

**Cited log line (verbatim):**
```
WARNING: Baseline is empty (run --snapshot first). Nothing to compare.
ERROR: Baseline is empty (tools/data/schema_baseline.json) — nothing was compared. Run `python tools/db_schema_snapshot.py --snapshot` against the target DB and commit the result.
```

**Next run must show:** a green run after tools/data/schema_baseline.json is populated by --snapshot with a reachable DB (DB_HOST/DB_USER set)
