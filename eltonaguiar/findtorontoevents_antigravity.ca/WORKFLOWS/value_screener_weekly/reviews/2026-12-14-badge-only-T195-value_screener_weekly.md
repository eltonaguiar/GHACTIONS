# badge-only T195 - `value_screener_weekly`

- run: [49231142425](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49231142425)
- event: schedule created `2026-12-14T06:57:13Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T07:11:14.0942780Z 2026-12-14 07:11:14,094 INFO __main__: Wrote 89 picks to alpha_engine/data/active_picks.json`
- supporting: `2026-12-14T07:00:30.0200338Z alpha_engine.value_screener_runner found — running`
- supporting: `2026-12-14T07:11:14.0947264Z 2026-12-14 07:11:14,094 INFO __main__: Wrote run report: reports/value_screener_runs/2026-12-14.md`
- supporting: `2026-12-14T07:11:14.1008491Z   "n_long_emitted": 22,`
- supporting: `2026-12-14T07:11:14.2100662Z Picks file: audit_dashboard/data/value_screener_picks.json`
- supporting: `2026-12-14T07:11:14.3756776Z With the provided path, there will be 1 file uploaded`
- supporting: `2026-12-14T07:11:14.9073827Z Uploaded bytes 862`
- issue: #2336
- note: SILENT_FAILURE — issue #2336. Cron `27 6 * * 1`, 36 runs. Run 49231142425 (2026-12-14 06:57Z): the real runner runs (`alpha_engine.value_screener_runner found — running`) and computes 49 inputs → 22 long picks; it writes `Wrote 89 picks to alpha_engine/data/active_picks.json` and a report to `reports/value_screener_runs/2026-12-14.md` (runner writes only those two paths — value_screener_runner.py lines 45-46). The workflow has NO commit step and its artifact globs three paths the runner never writes, so `Locate emitted picks JSON` falls through to `audit_dashboard/data/value_screener_picks.json` — a placeholder whose single main commit is 2a34571b (2026-11-20) with `generated_at: 2026-11-19T21:00:00Z` and note 'no picks emitted yet'. Artifact: 1 file, `Uploaded bytes 862`. Identical in 47766735411 (2026-12-07, `Wrote 79 picks`) and 46369077259 (2026-11-30, `Wrote 101 picks`) — all 862 B. On main, `reports/value_screener_runs/` has no committed run reports (latest path commit 2026-06-05 docs), and `alpha_engine/data/active_picks.json` is rewritten by other workflows within minutes (c4e0ad4b 2026-12-14T23:30Z). So every week's computed picks are discarded.
- run id resolved from this workflow's own `value_screener_weekly.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 18:31 EST
