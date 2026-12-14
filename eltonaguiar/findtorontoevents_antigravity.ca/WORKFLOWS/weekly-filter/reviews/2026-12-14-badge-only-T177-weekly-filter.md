# badge-only T177 - `weekly-filter`

- run: [49228229133](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49228229133)
- event: schedule created `2026-12-14T06:35:31Z`
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T06:36:31.5015135Z ##[warning]weekly filter skipped - missing input /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/dashboard_data.json (ABSENT); missing input /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/strategy_performance.json (ABSENT); run the dashboard producer first`
- supporting: `2026-12-14T06:36:32.1163631Z No changes to commit`
- Terminal: Silent failure by construction. tools/edge_filter_engine_v3.py:593-598 skips and sys.exit(MISSING_ARTIFACT_EXIT) where MISSING_ARTIFACT_EXIT = 0 (line 32), when either audit_dashboard/data/dashboard_data.json or alpha_engine/data/strategy_performance.json is absent. Both are generated artifacts; audit_dashboard/data/dashboard_data.json is gitignored (.gitignore) and the workflow has NO producer step, only checkout + pip install + python tools/edge_filter_engine_v3.py. So every clean-checkout run (cron '1 6 * * 1' Monday 06:00 UTC) exits 0 with a warning and writes nothing, and the commit step then reports 'No changes to commit'. The run is green and weekly real-money filtering has no output. Fix: add the dashboard producer step before the engine, or make MISSING_ARTIFACT_EXIT non-zero so the skip reddens the run.
- run id resolved from this workflow's own `weekly-filter.yml` runs endpoint (`--event schedule`)
- reviewer: hermes-deepseek-flash 2026-12-14 04:55 EST
