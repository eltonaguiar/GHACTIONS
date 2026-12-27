# Tick T384 - badge batch 80

Run time: 2026-12-27 16:45 EST (2026-12-27 21:45Z)
Scope: 8 workflow rows, alphabetical continuation after `polymarket-signals` (batch 79). Every row was `active`
in the live registry and had a recent `schedule` run on main, so each got a log review rather than a status-table read.
Verdicts: 8 GREEN_VERIFIED (several carrying live warning findings).

Method: live `state`/`path` per workflow from `GET /repos/.../actions/workflows/<file>`; run id resolved from each
workflow's own `/actions/workflows/<id>/runs?branch=main`; every log pulled with
`GET /repos/.../actions/runs/<id>/logs` (zip, unzipped in memory) and only timestamped runtime lines quoted -
echoed `run:` blocks, `[command]` lines, env blocks and git-cleanup boilerplate rejected. For `quan-engine-live`
the newest run was still `in_progress`, so the newest completed run was used.

| workflow | run id | state | verdict |
|---|---|---|---|
| populate-alpha-macro-daily | 52171966835 | active | GREEN_VERIFIED |
| portfolio-tracker | 52172130488 | active | GREEN_VERIFIED |
| portfolio-trackers | 52169549510 | active | GREEN_VERIFIED |
| pre-spike-scan | 51799783393 | active | GREEN_VERIFIED (0 picks) |
| prediction-market-agents | 52165406730 | active | GREEN_VERIFIED (warning finding) |
| prediction-quality-tracker | 52153886642 | active | GREEN_VERIFIED (warning findings) |
| qa-market-validation | 52171623586 | active | GREEN_VERIFIED |
| quan-engine-live | 52172773799 | active | GREEN_VERIFIED |

## populate-alpha-macro-daily - 52171966835 - GREEN_VERIFIED
- Latest run 2026-12-27T21:10Z, schedule, success. Fetched real market data and wrote it to MySQL:
  - `2026-12-27T21:11:11.6285922Z [populate_alpha_macro] start UTC=2026-12-27T21:11:02`
  - `2026-12-27T21:11:11.6287492Z   ^VIX: 312 rows (2025-10-03 → 2026-12-24)`
  - `2026-12-27T21:11:11.6289061Z [populate_alpha_macro] 309 common trading dates`
  - `2026-12-27T21:11:11.6289579Z [populate_alpha_macro] upserted 309 rows into alpha_macro`
  - `2026-12-27T21:11:11.6289865Z [populate_alpha_macro] done UTC=2026-12-27T21:11:11`
- No commit step by design: the output is a DB upsert, so there is nothing to push and the green is the script's
  own terminal line, not a masked step.
- Caveat recorded: the env block shows `DB_BACKTESTS_PASSWORD:` empty; the workflow only uses the stocks DB, and the
  upsert succeeded, so this is not a defect observed here.

## portfolio-tracker - 52172130488 - GREEN_VERIFIED
- Latest run 2026-12-27T21:11Z, schedule, success. Tests, book update, commit and push all real:
  - `2026-12-27T21:12:29.8040706Z 9 passed in 0.21s`
  - `2026-12-27T21:12:51.7428534Z sync: 2419 source events, 7 new lines`
  - `2026-12-27T21:12:51.7429210Z book: fund $54,000.00 equity $43,883.49 realized $-9,196.68 unrealized $-896.13 (29 open / 1196 closed)`
  - `2026-12-27T21:12:55.9492699Z [main 8344821b] portfolio-tracker: mark to market [skip ci]`
  - `2026-12-27T21:13:03.2346280Z Pushed successfully on attempt 1`
- Warning worth keeping: every crypto/FX mark skipped with `HTTP Error 451` (Binance geo-block from the runner),
  e.g. `mark BTC-USD: skipped (HTTPError: HTTP Error 451: )`. Equity marks still priced; the book is partly stale
  each run for those symbols.
- Also a `DeprecationWarning: 'Ticker.fast_info' is deprecated, use 'Ticker.info' instead` from yfinance.

## portfolio-trackers - 52169549510 - GREEN_VERIFIED
- Latest run 2026-12-27T20:50Z, schedule, success. Two trackers ran and wrote sidecars:
  - `2026-12-27T20:51:40.5332118Z   "total_trades": 37,` / `"wins": 13,` / `"losses": 24,`
  - `2026-12-27T20:51:40.5332791Z   "total_pnl_pct": -183.43,` / `"win_rate": 35.1,`
  - `2026-12-27T20:51:40.5333617Z   "current_equity": 8979.69,` / `"max_drawdown_pct": 10.68,`
  - `2026-12-27T20:53:40.0183535Z   C_technical_confluence         Eq=$ 10,406.11 WR= 58.3% Trades= 24 DD=1.1%`
  - `2026-12-27T20:53:40.0184018Z   E_multi_asset_proven           Eq=$ 11,456.48 WR= 58.7% Trades= 63 DD=1.2%`
  - `2026-12-27T20:53:40.0655837Z Wrote 21 theory rows -> /home/runner/work/.../audit_dashboard/data/theory_tracker.json`
  - `2026-12-27T20:53:45.3261404Z Pushed f2819f21 on index-only attempt 1`
- Note: 8 of the listed theory portfolios show `Trades= 0` (e.g. D_funding_contrarian, G_equity_mean_reversion,
  H_forex_carry_reversion, I_futures_commodity_momentum, J_etf_rotation) - they are still at seed equity $10,000,
  so the green badge is real but those lines carry no trading evidence yet.
- The push output includes GitHub's own `remote: GitHub found 2 vulnerabilities ... (2 high)` dependabot notice;
  not a failure of this run.

## pre-spike-scan - 51799783393 - GREEN_VERIFIED (0 picks)
- Latest run 2026-12-25T14:28Z, schedule, success. Cron is Mon-Fri, and 2026-12-25 was Friday; the next run waits
  for the next weekday, so the age is the schedule, not a stall. The scan executed over 27 tickers:
  - `2026-12-25T14:29:49.7422124Z 14:29:49 [INFO] Pre-spike scan | stage=PRE_SPIKE | 27 tickers | min_score=60`
  - `2026-12-25T14:29:59.0848746Z Scan complete: 0 picks | 27 pre-filtered | 0 fetch-failed`
  - `2026-12-25T14:29:59.0854216Z 14:29:59 [INFO] Saved 0 picks → /home/runner/work/.../STOCKS/scanners/data/pre_spike_picks.json`
  - `2026-12-25T14:29:59.5095619Z [main dce8318a] auto: pre-spike scan 2026-12-25T14:29:59Z [skip ci]`
  - `2026-12-25T14:30:05.9772961Z Pushed successfully on attempt 1`
- 0 picks with 0 fetch failures is an honest outcome (no ticker passed min_score), not a crash mask.
- next_run_must_show: either a non-zero pick count or a documented reason the 27-ticker universe never scores >=60.

## prediction-market-agents - 52165406730 - GREEN_VERIFIED (warning finding)
- Latest run 2026-12-27T20:15Z, schedule, success. Agents read real Polymarket odds and wrote picks:
  - `2026-12-27T20:28:28.5619248Z 2026-12-27 20:28:28,561 [pm_macro_exp] Wrote 6 picks -> pm_macro_expansion_signals.json (+ mirror pm_macro_expansion_picks.json)`
  - `2026-12-27T20:28:28.5620522Z   polymarket MACRO   95.0%  GDP growth: Will Eurozone annual GDP growth in 2026 be between 1.0% an`
  - `2026-12-27T20:28:28.5622583Z   polymarket RATES   82.0%  Treasury yield: Will the 30-year Treasury yield dip below 5.30% in 202`
  - `2026-12-27T20:28:29.5923718Z [main c3e2eae3] Prediction market agents scan 2026-12-27 20:28 UTC [skip ci]`
  - `2026-12-27T20:28:33.6071573Z Pushed successfully on attempt 1`
- Warning finding: the push was about to revert a shared publisher and the guard caught it:
  - `2026-12-27T20:28:31.8010265Z hub-vintage-guard: alpha_engine/data/active_picks.json reverts origin/main: drops 0 row(s) it still holds and resurrects 2 row(s) it deleted`
  - `2026-12-27T20:28:31.9103506Z hub-vintage-guard: restored 1 JSON publisher(s) from origin/main: alpha_engine/data/active_picks.json`
  This means the workflow writes `active_picks.json` from a copy that was stale relative to origin/main. The guard
  saved the data this run, but the writer should re-read the file immediately before writing rather than rely on the guard.

## prediction-quality-tracker - 52153886642 - GREEN_VERIFIED (warning findings)
- Latest run 2026-12-27T18:39Z, schedule, success. Real reads, computed metrics and saved history:
  - `2026-12-27T18:40:54.4127019Z 2026-12-27 18:40:54 [PredictionQuality] INFO Active: 86, Closed: 528, History entries: 720`
  - `2026-12-27T18:40:54.8822624Z 2026-12-27 18:40:54 [PredictionQuality] INFO BTC price fetched: $50140.97 from data-api.binance.vision`
  - `2026-12-27T18:40:55.2840052Z 2026-12-27 18:40:55 [PredictionQuality] INFO   Directional Accuracy: 21.52%`
  - `2026-12-27T18:40:55.2840972Z 2026-12-27 18:40:55 [PredictionQuality] INFO   Cumulative PnL 24h/7d/30d: -389.98% / -368.02% / -368.02%`
  - `2026-12-27T18:40:55.2841740Z 2026-12-27 18:40:55 [PredictionQuality] INFO   Sharpe: -12.0691  Sortino: None`
  - `2026-12-27T18:40:55.2842277Z 2026-12-27 18:40:55 [PredictionQuality] INFO   Max Drawdown: 955.70%`
  - `2026-12-27T18:40:55.2847647Z 2026-12-27 18:40:55 [PredictionQuality] INFO Saved to /home/runner/work/.../alpha_engine/data/prediction_quality_history.json`
- The push took four attempts and the retry loop did its job (`Push failed on attempt 1, backing off 3s...`,
  `Push failed on attempt 2, backing off 9s...`, attempt 3 `ref-lock race, extended backoff 18s...`), ending in
  `2026-12-27T18:41:40.4856418Z    c3aee2412..6e9f45826  HEAD -> main` and `Pushed successfully on attempt 4`.
- Warning findings: `Max Drawdown: 955.70%` is above 100%, which cannot be a drawdown of an unlevered equity curve -
  either the metric compounds per-trade returns with the wrong sign/base, or it is summing percentage returns
  instead of measuring peak-to-trough on equity. Directional Accuracy 21.52% and Sharpe -12.07 are separately real
  performance signals the owner should see. Also `WARNING Binance Futures ping failed - BINANCE_FUTURES_DISABLED=True
  for this session`, so any futures-dependent part of the metrics is degraded. The pip cache save failure
  (`another job may be creating this cache`) is benign.

## qa-market-validation - 52171623586 - GREEN_VERIFIED
- Latest run 2026-12-27T21:07Z, schedule, success. The ledger ran over a fresh snapshot and reported a real verdict:
  - `2026-12-27T21:15:59.8776933Z QA ledger: 186 picks from a snapshot 36 min old (limit 150 min), 0 flags (0 critical) -> /home/runner/work/.../audit_dashboard/data/qa_market_validation.json`
  - `2026-12-27T21:15:59.8778320Z   BOND             n=   56 unpriced=0 zero=0 blank_tp/sl=0 demoted=0 mismatch=0 stale=0 div=0 bounds=0 self=0 quar=0`
  - `2026-12-27T21:15:59.8779972Z   EQUITY           n=   31 unpriced=0 zero=0 blank_tp/sl=0 demoted=1 mismatch=0 stale=0 div=0 bounds=0 self=0 quar=0`
  - `2026-12-27T21:15:59.8781062Z   ETF              n=   72 unpriced=0 zero=0 blank_tp/sl=0 demoted=0 mismatch=0 stale=0 div=0 bounds=0 self=0 quar=0`
  - `2026-12-27T21:15:59.8781889Z   FOREX            n=   24 unpriced=0 zero=0 blank_tp/sl=0 demoted=0 mismatch=0 stale=0 div=0 bounds=0 self=0 quar=0`
- The run step took 21:08:59 -> 21:15:59 (7 min) for 186 picks. One EQUITY pick was demoted; no flags.

## quan-engine-live - 52172773799 - GREEN_VERIFIED
- Newest run at check time (52176308436, 21:46Z) was still in_progress, so this is the newest completed run,
  2026-12-27T21:16Z, schedule, success. The engine scanned the real market and exported its analysis:
  - `2026-12-27T21:19:24.7567905Z 2026-12-27 21:19:24,756 [QuanEngine.MarketAnalysis] INFO: Analysis complete: 48 pairs scanned`
  - `2026-12-27T21:19:24.7568392Z 2026-12-27 21:19:24,756 [QuanEngine.MarketAnalysis] INFO: Next best buys: 15`
  - `2026-12-27T21:19:24.7568829Z 2026-12-27 21:19:24,756 [QuanEngine.MarketAnalysis] INFO: Market bias: BULLISH`
  - `2026-12-27T21:19:24.7569606Z 2026-12-27 21:19:24,756 [QuanEngine.MarketAnalysis] INFO: Exported to /home/runner/work/.../quan_engine/data/market_analysis.json`
  - `2026-12-27T21:19:24.7573568Z 2026-12-27 21:19:24,756 [QuanEngine.Scanner] INFO: Market analysis: 48 pairs, bias=BULLISH, next-best-buys=15`
- Warning: `2026-12-27T21:19:23.4670274Z ... WARNING: Failed to fetch KASUSDT (all endpoints): HTTP Error 400: Bad Request`
  followed by `KASUSDT: insufficient data` - one pair dropped, the other 48 analyzed.
