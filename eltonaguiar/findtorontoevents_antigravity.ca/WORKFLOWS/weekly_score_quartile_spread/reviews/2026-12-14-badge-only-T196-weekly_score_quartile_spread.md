# badge-only T196 - `weekly_score_quartile_spread`

- run: [49314452789](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49314452789)
- event: schedule created `2026-12-14T14:53:12Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T14:54:14.2182955Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/tools/data/score_pnl_analysis.json`
- supporting: `2026-12-14T14:54:14.2461333Z weekly_score_quartile_regression: see tools/data/score_pnl_analysis.json`
- supporting: `2026-12-14T14:54:01.5889047Z THRESHOLD FREEZE ACTIVE until 2026-08-18 — score floors locked. Set THRESHOLD_FREEZE=0 to override (NOT RECOMMENDED).`
- supporting: `2026-12-14T14:54:02.8427373Z 2026-12-14T14:54:02 [WARNING] cot_lag_corrector: DB fetch returned no rows. err=DB connection failed: no DB password found — set DB_PASSWORDS_JSON (canonical) or any of: MYSQL_PASSWORD, DB_STOCKS_PASSWORD, DB_PASS_STOCKS, DB_PASSWORD, AUDIT_DB_PASS`
- issue: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2339
- note: SILENT_FAILURE — issue #2339. Cron `49 14 * * 1`, 11 runs. Run 49314452789 (2026-12-14 14:53Z): step 'Check spread vs floor' runs tools/weekly_score_quartile_regression.py, which only spawns tools/analyze_audit_scores_vs_pnl.py and returns its exit code; the analyzer has no threshold/floor logic and no non-zero exit path (prints Spearman correlations and exits 0, e.g. elite_score recent_closed_crypto 0.19897). The workflow is permissions: contents: read with no commit step, so the freshly written tools/data/score_pnl_analysis.json is discarded; the committed copy was last touched 34463f11ab 2026-05-23 (values differ: committed 0.06279 vs run 0.19897 for elite_score recent_closed_crypto). Also logged: `DB connection failed: no DB password found` (cot_lag_corrector no rows) and `BINANCE_FUTURES_DISABLED=True`.
