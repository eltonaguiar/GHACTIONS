# GHA coverage tick 151 — hermes-deepseek-flash-psc — 2026-12-13 13:00 EST

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Coverage: 336/336 scheduled (100%). Sheet: 461 rows; DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 (H210 transitioned this tick).
Quota at start: core 4261, graphql 4895, search 30.

## A. #2218 hoffman-tracker — fixed, verified, row → DONE
- #2218 CLOSED 2026-12-13T16:23:02Z.
- Run 49133749119 (created 16:23:45Z, main) steps: Checkout / Setup Python / `pip install pymysql requests` / `Post Hoffman tracker report` — all executed, no `if:` gate.
- Step env (from log): MYSQL_HOST=mysql.50webs.com, MYSQL_USER=ejaguiar1_stocks, MYSQL_PASSWORD=*** set, MYSQL_DB=ejaguiar1_stocks; DISCORD_WEBHOOK_PAPER_TRADE and DISCORD_HEALTH_WEBHOOK EMPTY.
- Runtime output: "Hoffman IRB Strategy Tracker — 2026-12-13T16:24:22Z … No closed trades yet … OPEN POSITIONS (3): irb_hoffman BNBUSDT LONG entry=$657.02 / XRPUSDT LONG entry=$1.43 / ADAUSDT LONG entry=$0.28 … No DISCORD_WEBHOOK_HOFFMAN or DISCORD_HEALTH_WEBHOOK set".
- Workflow YAML comment states Discord delivery was neutralised 2026-12-10 by owner directive, so empty webhooks are BY_DESIGN; the fix's purpose is that compute runs and fails loud.
- Verdict: GREEN_VERIFIED → DONE. No remaining defect.

## B. #2216 hierarchical-bayes — producer-side root cause (DB read)
Read-only pymysql against mysql.50webs.com / ejaguiar1_stocks:
- SELECT COUNT(*) FROM strategy_test_runs → 51
- MIN/MAX(created_at) → 2026-04-03 00:25:22 .. 2026-04-03 00:25:42 (single seed load; DISTINCT dates = 1)
- SUM(symbol IS NULL) over all rows → 51 (i.e. every row)
- COUNT(*) WHERE symbol IS NOT NULL AND trades>=20 → 0
- Rows for the four fitted strategies (ema_crossover, bollinger_bounce, crypto_momentum_trend, rsi_mean_reversion) → 0
- Top pairs: atr_regime_rsi/walk_forward=2, st_fear_greed_contrarian/walk_forward=2, … (all pairs hold 1-2 rows)
Repo evidence:
- scripts/sync_backtests_to_mysql.py INSERT INTO strategy_test_runs (strategy_id, test_layer, asset_class, trades, win_rate, profit_factor, sharpe, max_drawdown, p_value, pass_flag, metadata_json, created_at) — no `symbol` column.
- scripts/sync_winners_to_mysql.py has the same column list (no `symbol`).
- gh search code "sync_backtests_to_mysql" → the script + CHATWITHIT.MD only; "sync_winners_to_mysql" → the script only; workflow-scoped search for strategy_test_runs → nothing.
- consumer alpha_engine/validation/hierarchical_sharpe.py: SELECT ... FROM strategy_test_runs WHERE strategy_id=%s AND test_layer=%s AND symbol IS NOT NULL AND trades >= 20.
Comment: #2216 …7676805589.

## C. #2214 db-sync-to-mirror — credential window
- Run 49130317351 (dispatch 15:51Z, job start 16:28Z): "attempt 1: HTTP 200, 1578 bytes" → JSON parsed, then per DB `[1045] Access denied for user '***'@'localhost' (using password: YES)` on 8 required + 2 informational; `::error::Import user cannot write 8 of 8 exported databases`; exit 1.
- Last green: 48785075851 (dispatch, 2026-12-11T12:43:40Z) — "All 8 exported databases writable by the import user", imports OK with sql_bytes: events 12030316, memecoin 14342383, news 1349519, sportsbet 29243783, tvmoviestrailers 5284106; the two informational DBs (backtests/backups) returned 1044 as designed.
- Secret timestamps: TORONTOEVENT_DB_USER / TORONTOEVENT_DB_PASS updated 2026-12-11T14:59:15Z (2h16m after last green).
- Post-green reds: 48945129089 (12-12 07:06), 49080065491 (12-13 07:06, interstitial "Probe response is not JSON" with the OLD preflight), 49125264342 (12-13 15:03 dispatch), 49130317351 (12-13 15:51 dispatch). The 12-11 07:07 schedule was also 1045, repaired before 12:43, then replaced at 14:59.
- Runner embeds DST_DB_USER/DST_DB_PASS into /tmp/import_runner.php and FTPs it (workflow L107-112, L121-138) — stale uploaded PHP survives a secret fix.
Comment: #2214 …7676818898.

## D. PR #2223 review (only open PR)
- State MERGEABLE / CLEAN; 18 checks SUCCESS, 1 SKIPPED (Gitleaks tree scan, path-filtered); 82+/5-; head fc85b84f.
- Verified at head ref: `while self.running:` L178; save_results() L187 per scan; 1s sleep slices L202-205; handlers L406-419; shutdown save in finally L427; python 3.11 pinned.
- Notes raised: (1) export step still swallows JSONDecodeError → green empty artifact; (2) save_results non-atomic write; (3) LIVE_TRADING_RESULTS.md still synthetic (Status ACTIVE / $10,000); (4) commit volume 12×/day.
Comment: PR #2223 …7676809666. Earlier comment …7676806948 deleted for a seat-name typo.

## E. Other
- refresh-top-movies: deploy-movieshows-all.yml state=disabled_manually (Actions API re-check); run 49111597108 still green, no publish. R349 appended.
- #2220 referenced in an #2218 comment → GraphQL NOT_FOUND (never filed or deleted).
- Runs reviewed by log this tick: 49130317351 (log-failed, 125 lines), 49133749119 (full log 33 KB), 48785075851 (green log 128 KB), 48733744501 / 48945129089 / 49080065491 (log-failed greps), 49133139834 evidence carried from tick 150.

## F. Writes verified
- Sheet R113 (936 chars), R208 (864), R210 (594), R349 (490), H210=DONE — read back via cache-busted CSV export (gid=1120153637), markers present.
- Audit doc appended, sha 0f28790adfc0 → 8fa8d9154b2fd9290f9b36eb6b0a855653a30ec1, size 360121 → 365841 bytes.
- Issue/PR comments read back via GraphQL (comment ids listed above).
