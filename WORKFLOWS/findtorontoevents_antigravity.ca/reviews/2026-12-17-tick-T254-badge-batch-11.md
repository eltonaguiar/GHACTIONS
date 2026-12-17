# Badge-only backlog batch (8 rows) - 2026-12-17 tick T254

Each row was a scheduled workflow carrying a green run badge. Verdicts below cite a run id and
verbatim timestamped runtime lines from that workflow's OWN runs endpoint (findtorontoevents_antigravity.ca).
Only runtime output lines are cited; source-echoed script lines (ANSI `\x1b[36;1m`-prefixed) are rejected.

## VERIFIED (run did its job, real runtime evidence)

### buy-now-analysis - run 49944073752 - GREEN_VERIFIED
- `2026-12-17T00:44:58.7447283Z Analysis complete`
- `2026-12-17T00:44:58.7847870Z Tracking updated`
- `2026-12-17T00:45:03.6058768Z hub-vintage-guard: OK local hub 2026-12-14T12:42:08.702700+00:00 >= origin/main 2026-12-14T12:42:08.702700+00:00`
- `2026-12-17T00:45:03.6870359Z source-reversion-guard: OK no protected source path is stale vs origin/main`
- `2026-12-17T00:45:05.4117060Z Pushed successfully on attempt 1`
- Buy-now analysis ran (wrote `buy_now_report.txt` + `pick_tracking.json`), passed both guards, pushed. VERIFIED.

### copytrader-tracker - run 49977706947 - GREEN_VERIFIED
- `2026-12-17T04:42:48.8653278Z [STALE GUARD] Skipping BNBUSDT: same entry $644.09 as last SL hit -- pick not refreshed`
- `2026-12-17T04:42:48.8686554Z Total realized P&L: $+14,215.62`
- `2026-12-17T04:42:54.6928884Z Pushed successfully on attempt 1`
- Tracker computed realized P&L, applied stale guard, pushed. VERIFIED.

### correlation-monitor - run 49944811954 - GREEN_VERIFIED
- `2026-12-17T00:49:44.4173616Z [CORR] 53 active picks loaded`
- `2026-12-17T00:49:44.4177188Z [CORR] ALERT [MEDIUM]: crypto is 64.2% of picks (threshold: 60%)`
- `2026-12-17T00:49:44.4179898Z [CORR] Report saved to .../alpha_engine/data/correlation_report.json`
- `2026-12-17T00:49:44.4180873Z [CORR] Completed in 15.5s`
- `2026-12-17T00:50:19.2391547Z Pushed successfully on attempt 3`
- Monitor loaded 53 picks, raised a real MEDIUM-concentration alert, wrote report, pushed (after 2 ref-lock retries). VERIFIED.

### crypto-smart-picks - run 49977897049 - GREEN_VERIFIED
- `2026-12-17T04:44:03.2710004Z [coingecko_adv_fetcher] Wrote 986 symbols to .../alpha_engine/data/coingecko_adv_cache.json`
- `2026-12-17T04:44:03.3439258Z ADV cache OK: 986 symbols (fetched 2026-12-17T04:44:03Z)`
- `2026-12-17T04:44:24.9344442Z Picks saved to .../alpha_engine/data/crypto_smart_picks.json`
- `2026-12-17T04:44:24.9348092Z Scan complete: 0 signals from 12 symbols`
- `2026-12-17T04:44:25.4506347Z [main 8648ee97] Crypto Smart Picks: scan + portfolio update - 2026-12-17 04:44 UTC [skip ci]`
- `2026-12-17T04:44:32.2703746Z Pushed successfully on attempt 1`
- ADV gate refreshed (986 symbols), scanner ran all 12 symbols, wrote picks, committed and pushed. 0 signals is a legit market outcome. VERIFIED.

### daily-feed-summary - run 49973852465 - GREEN_VERIFIED
- `2026-12-17T04:13:11.6355663Z Fetching daily picks (all)...`
- `2026-12-17T04:13:11.6359061Z Summary written to: .../daily-feed/data/summary.json`
- `2026-12-17T04:13:12.4815876Z FTP deploy complete: daily-feed/data/summary.json`
- Summary generator fetched all pick sources, wrote summary.json, and deployed it to the live site via FTP. VERIFIED.

### proven-strategies-scanner - run 49979193824 - GREEN_VERIFIED
- `2026-12-17T04:57:57.1137929Z PHASE 1: BACKTESTING`
- `2026-12-17T04:57:57.1142309Z Results: 44 trades | WR: 61% | PnL: +50.3%` (TSMOM backtest)
- `2026-12-17T04:57:57.1158557Z Total picks: 3`
- `2026-12-17T04:57:57.1159152Z Saved to: .../proven_strategies/data/proven_strategy_picks.json`
- `2026-12-17T04:57:57.1533394Z Proven strategies generated 3 picks`
- `2026-12-17T04:57:57.1533939Z Merged 3 new proven strategy picks`
- Backtests ran (TSMOM 44 trades WR61% +50.3%), generated live picks, saved and merged. VERIFIED (no push needed — no new diff after merge).

### crypto-ohlcv-refresh - run 49979510368 - GREEN_VERIFIED (with data-gap observation)
- `2026-12-17T05:05:18.2844125Z [INFO] Done | symbols: 183 success, 38 failed, 0 skipped | total rows upserted: 659`
- `2026-12-17T05:05:19.1865680Z crypto_ohlcv fresh: OK`
- Refresh upserted 659 rows and the freshness gate passed (latest bar age 0.1h). 659 rows written means the pipeline works.
- **Observation:** the run logged **884 `Binance HTTP error ... 451`** lines across 38 symbols (e.g. `XRPUSDT`, `ZECUSDT`, `XLMUSDT`) — Binance HTTP 451 (Unavailable For Legal Reasons) is a geo/legal restriction, not a transient failure. The refresh still succeeds for 183 symbols and reports green, but those 38 symbols are persistently blocked each run. Not a workflow break (the run does its job), but a recurring data-coverage gap worth the owner knowing.

## BADGE GREEN BUT PROBLEM (green badge hides a silent DB-write gap)

### cross-aggregator - run 49984575331 - BADGE_GREEN_BUT_PROBLEM
- `2026-12-17T05:34:02.5970547Z [SMART MONEY] API status: 200`
- `2026-12-17T05:34:02.5973282Z Output: .../smart_money/data/active_picks.json (6 picks)`
- `2026-12-17T05:35:53.2562062Z [main c2b8ba09] Cross-system aggregation 2026-12-17 05:35 UTC [skip ci]` (5 files changed, +567/-1609)
- `2026-12-17T05:36:00.3644979Z Pushed successfully on attempt 1`
- **Finding:** all **62/62** `MySQL record_raw_pick` calls logged `record_raw_pick wrote no rows for <uuid> (run 58664e69-...); removing the SQLite row so the pick is not counted`. 62 of 62 — i.e. **every** pick write to the MySQL `raw_pick` table returned 0 rows and was silently dropped from counting. The workflow still commits the aggregation to git and exits green.
- Why it matters: the MySQL record leg is not persisting any picks (0/62), yet nothing fails. This is a silent data-loss path under a green badge — the aggregated picks exist in git but never land in the MySQL raw_pick table. Worth confirming against the DB (table name / column mismatch, or the write is gated by a condition that never holds). If intentional via the "remove so pick is not counted" guard, the guard is firing on 100% of picks, which is itself a regression signal. Verdict: workflow executed (scan + commit + push) but the DB leg is broken.

## Notes / minor observations
- No hard step failures in this batch; all 8 runs concluded success and did real core work.
- GitHub advisory noise appears in push steps (11 vulnerabilities: 3 high, 7 moderate, 1 low) — not a workflow defect.
- T251 defects (sec-edgar-fetch jq path, refresh-creator masked 500) remain open and were not re-reviewed here.
