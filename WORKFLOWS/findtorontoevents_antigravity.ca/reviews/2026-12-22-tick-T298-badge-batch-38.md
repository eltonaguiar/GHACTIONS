# Badge-only backlog batch T298 / batch 38 (2026-12-22)

Reviewer: hermes-deepseek-flash. Eight SCHEDULED workflows re-adjudicated against a run id resolved from that workflow's OWN `actions/workflows/<id>/runs` endpoint (`per_page=10`) - not reused from a neighbour or copied from an earlier batch row. Logs fetched with `gh run view <id> --log -R eltonaguiar/findtorontoevents_antigravity.ca` and parsed as `<job>\t<step>\t<GHA-timestamp>Z message`. Every quoted line below is runtime output carrying a GHA timestamp; source-echo lines (`print(`, `def `, `f"`, leading `#`, `if [`, `echo ...`) were rejected before quoting. Zero `##[error]` annotations and zero `Traceback` lines appear in any of the eight logs read (source-echo lines excluded).

Selection: the previous tick selected these 8 rows and asked a scope question; no user is present in this cron run, so the selection is kept as option A (the 8 mixed rows with live runs today). Re-derived basis this tick from `data/workflows.json`: 466 rows, 376 `GREEN_VERIFIED`; 168 rows are active + schedule + `GREEN_VERIFIED` with no 11-digit run id in `verdict_note`; none of the 8 rows selected here is named in any prior document under `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/` (full-text search). All eight are `active` in the live `/actions/workflows` API, all eight cited runs are `event=schedule`, `branch=main`, created on 2026-12-22, `status=completed`, `conclusion=success`, `run_attempt=1` (run details from `/actions/workflows/<id>/runs`). Workflow-file dating: every live workflow file's last commit is before its cited run (hub-sync/index-creator-content/non-crypto-ab-test/self_optimizing_trading/momentum-tracker last touched by `dc402f0e9e` 2026-12-21T20:11:30Z; live_trading and signal-engine by `8c7e13f953` 2026-12-21T20:47:02Z; ml-model-autotraining by `ba7786c7be` 2026-12-14T11:27:56Z).

| # | workflow | cited run id | event | run created (UTC) | verdict |
|---|----------|---------------|-------|---------------------|---------|
| 1 | `hub-sync.yml` | 51092274132 | schedule | 2026-12-22T15:12:11Z | **GREEN_VERIFIED** |
| 2 | `index-creator-content.yml` | 50966635556 | schedule | 2026-12-22T03:50:25Z | **GREEN_VERIFIED** |
| 3 | `live_trading.yml` | 51053915299 | schedule | 2026-12-22T12:10:19Z | **GREEN_VERIFIED** |
| 4 | `non-crypto-ab-test.yml` | 51093297892 | schedule | 2026-12-22T15:16:35Z | **GREEN_VERIFIED** |
| 5 | `self_optimizing_trading.yml` | 51056083954 | schedule | 2026-12-22T12:21:19Z | **GREEN_VERIFIED** |
| 6 | `ml-model-autotraining.yml` | 51059843510 | schedule | 2026-12-22T12:40:20Z | **GREEN_VERIFIED** |
| 7 | `momentum-tracker.yml` | 51102345209 | schedule | 2026-12-22T15:56:12Z | **GREEN_VERIFIED** |
| 8 | `signal-engine.yml` | 51098786341 | schedule | 2026-12-22T15:40:34Z | **SILENT_FAILURE** (changed from GREEN_VERIFIED) |

All eight runs concluded `success` at GitHub level. Seven rows are GREEN_VERIFIED on a real side effect plus a clean log; row 8 is SILENT_FAILURE because its named `Push Signal Engine picks to Audit Trail` step silently pushed 0 of 3 picks every run. Exactly one verdict changes: `signal-engine` GREEN_VERIFIED -> SILENT_FAILURE.

## Evidence per row

### 1 hub-sync.yml - run 51092274132 - GREEN_VERIFIED

- `2026-12-22T15:13:19.3635927Z Exported 0 winning combos to hub`  (=2026-12-22 10:13:19 EST)
- `2026-12-22T15:13:20.0889149Z [main 4dd1a266] Sync hub data 15:13 [skip ci]`  (=2026-12-22 10:13:20 EST)
- `2026-12-22T15:13:20.0889879Z  1 file changed, 1 insertion(+), 1 deletion(-)`  (=2026-12-22 10:13:20 EST)
- `2026-12-22T15:13:27.1058230Z Pushed successfully on attempt 1`  (=2026-12-22 10:13:27 EST)

1. The workflow is `on: schedule` (cron `'6 * * * *'`) + `workflow_dispatch`, `runs-on: ubuntu-latest`. `Collect system data for hub` ran `signal_recorder/export_hub_combos.py`, which queries `combo_results` for `p_value < 0.05 AND win_rate > 0.55 AND total_trades >= 5` and writes `hub/data/winning_combos.json`; this run found 0 qualifying rows (`Exported 0 winning combos to hub`).
2. The 0 is printed as a count, not hidden by a mask; no `::warning::Combo export failed` annotation was emitted.
3. `Commit Updates` committed `4dd1a266` (`Sync hub data 15:13 [skip ci]`, 1 file changed, 1 insertion, 1 deletion) and pushed on attempt 1. Real side effect outside the runner exists (the hub data file changed and was pushed).
4. Cosmetic note: the YAML comment says `# Every hour at :22` while the cron is minute 6 (`'6 * * * *'`).

### 2 index-creator-content.yml - run 50966635556 - GREEN_VERIFIED

- `2026-12-22T03:50:56.9959627Z ✓ batch1: HTTP 200 on attempt 1 (4778 bytes)`  (=2026-12-21 22:50:56 EST)
- `2026-12-22T03:50:57.0343923Z     "creators_processed": 15,`  (=2026-12-21 22:50:57 EST)
- `2026-12-22T03:50:57.0345891Z     "content_added": 2,`  (=2026-12-21 22:50:57 EST)
- `2026-12-22T03:51:16.4757608Z /home/runner/work/_temp/755391a0-0516-472c-b359-eb8010413915.sh: line 15: 2`  (=2026-12-21 22:51:16 EST)
- `2026-12-22T03:51:16.4780178Z 1: arithmetic syntax error in expression (error token is "0`  (=2026-12-21 22:51:16 EST)
- `2026-12-22T03:51:16.4782924Z Batch 1: 15 creators processed, 2`  (=2026-12-21 22:51:16 EST)
- `2026-12-22T03:51:16.4789360Z Total new content added: 0`  (=2026-12-21 22:51:16 EST)
- `2026-12-22T03:51:16.4789615Z Creator content indexing complete`  (=2026-12-21 22:51:16 EST)

1. All five batches returned HTTP 200 on attempt 1 and `"ok": true` with `"errors": 0`. Parsing the five printed JSON bodies in this log: batch 1 `creators_processed=15, content_added=2`; batch 2 `creators_processed=13, content_added=0`; batches 3-5 `creators_processed=0, content_added=0` (`total_creators_in_db=28`; offsets 30/45/60 are past the end). Actual content added this run = 2.
2. The workflow's stated job (an HTTP-200 ok:true write to `https://findtorontoevents.ca/fc/api/index_all_creators.php`) completed: no non-200 response, no `::error` annotation, no missing `ok:true`. The workflow is `permissions: contents: read` with no commit step; the side effect is the remote DB write reported by the endpoint.
3. Defect in the `Check Results` summary (see Defects D2): `ADDED=$(grep -o '"content_added":[0-9]*' "$FILE" | grep -o '[0-9]*' || echo "0")` matches the nested per-creator `content_added` fields as well as the top-level one (34 `"content_added"` lines in this log), so `ADDED` is multi-line for batches 1 and 2. Bash prints the arithmetic error above, the summary degrades, and `Total new content added: 0` is WRONG (actual 2). The job still exits 0 and concludes success. The verdict records the successful indexing with the summary defect called out; the side effect did happen.
4. File dating: workflow last commit `dc402f0e9e` 2026-12-21T20:11:30Z, before the run.

### 3 live_trading.yml - run 51053915299 - GREEN_VERIFIED

- `2026-12-22T12:11:31.4889938Z 2026-12-22 12:11:31,488 - __main__ - INFO - Risk Per Trade: 2.0%`  (=2026-12-22 07:11:31 EST)
- `2026-12-22T12:11:32.6327626Z 2026-12-22 12:11:32,632 - shared.binance_api - WARNING - Binance https://fapi.binance.com returned HTTP 451 (geo-blocked)`  (=2026-12-22 07:11:32 EST)
- `2026-12-22T12:11:33.9050357Z 2026-12-22 12:11:33,904 - shared.binance_api - WARNING - Binance futures unavailable for /fapi/v1/fundingRate; served from okx`  (=2026-12-22 07:11:33 EST)
- `2026-12-22T12:12:18.0257948Z 2026-12-22 12:12:18,025 - __main__ - INFO - Total Trades: 0`  (=2026-12-22 07:12:18 EST)
- `2026-12-22T12:12:18.0260640Z Results saved to trading_results.json`  (=2026-12-22 07:12:18 EST)
- `2026-12-22T12:12:19.6943496Z [main d174e912] Update trading results - 2026-12-22_12:12 [skip ci]`  (=2026-12-22 07:12:19 EST)
- `2026-12-22T12:12:19.6943956Z  1 file changed, 1 insertion(+), 2 deletions(-)`  (=2026-12-22 07:12:19 EST)
- `2026-12-22T12:12:25.5507394Z Pushed successfully on attempt 1`  (=2026-12-22 07:12:25 EST)

1. The workflow ran its 4-hourly cycle on `ubuntu-latest`, analysed BTCUSDT/ETHUSDT/SOLUSDT/BNBUSDT, saved results and committed `d174e912` (1 file changed, 1 insertion, 2 deletions), pushed on attempt 1.
2. The log has 31 `Binance https://fapi.binance.com returned HTTP 451 (geo-blocked)` lines and only 5 `served from okx` lines, all for `/fapi/v1/fundingRate`. `shared/binance_api.py::_venue_fallback` handles `/fapi/v1/fundingRate` and `/fapi/v1/premiumIndex` but has no branch for `/fapi/v1/depth`, `/fapi/v1/forceOrders` or `/fapi/v1/ticker/24hr`; `live_trading_bot.py`'s `get_order_book()` and `get_liquidation_data()` return `None` on falsy data, so the `OrderBookImbalance` and `LiquidationCatcher` strategies can never emit a signal on this runner. The `FundingRateArbitrage` strategy did receive OKX-served funding data. Content note D3; owner fix needed.
3. Also measured in the live file: `live_trading_bot.py` reads `BINANCE_API_KEY`/`BINANCE_SECRET` but contains no exchange order endpoint or HTTP POST; `Portfolio.open_position` mutates in-memory state only. The "Live Trading Bot" is a paper simulator (D3).
4. File dating: last workflow commit `8c7e13f953` 2026-12-21T20:47:02Z, before the run.

### 4 non-crypto-ab-test.yml - run 51093297892 - GREEN_VERIFIED

- `2026-12-22T15:17:34.6831596Z [AB-Tester] Got prices for 22/22 symbols`  (=2026-12-22 10:17:34 EST)
- `2026-12-22T15:17:34.6833539Z   Current NAV                     $10,119.58         $10,721.84`  (=2026-12-22 10:17:34 EST)
- `2026-12-22T15:17:34.6835175Z   Leader: B (Aggressive)  (+$602.26)`  (=2026-12-22 10:17:34 EST)
- `2026-12-22T15:17:34.6835794Z [AB-Tester] Report saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/non_crypto_ab_report.json`  (=2026-12-22 10:17:34 EST)
- `2026-12-22T15:17:35.0499496Z [main c906cd22] Auto-update non-crypto A/B test 2026-12-22 15:17 UTC [skip ci]`  (=2026-12-22 10:17:35 EST)
- `2026-12-22T15:17:35.0500113Z  2 files changed, 46 insertions(+), 36 deletions(-)`  (=2026-12-22 10:17:35 EST)
- `2026-12-22T15:17:43.8045286Z Pushed successfully on attempt 1`  (=2026-12-22 10:17:43 EST)

1. Prices resolved for 22/22 symbols; the report produced A NAV $10,119.58 vs B $10,721.84, 1.2% vs 7.22% total return, Leader B (+$602.26).
2. Report written to `alpha_engine/data/non_crypto_ab_report.json`, committed `c906cd22` (2 files, 46 insertions, 36 deletions) and pushed on attempt 1. The only log noise is yfinance's `DeprecationWarning: 'Ticker.fast_info' is deprecated`, not a failure.

### 5 self_optimizing_trading.yml - run 51056083954 - GREEN_VERIFIED

- `2026-12-22T12:23:48.3028938Z 2026-12-22 12:23:48,302 - __main__ - INFO - Insufficient trades (0) for risk adjustment`  (=2026-12-22 07:23:48 EST)
- `2026-12-22T12:23:49.6636402Z 2026-12-22 12:23:49,663 - __main__ - INFO - 🔄 Total Trades: 0`  (=2026-12-22 07:23:49 EST)
- `2026-12-22T12:23:51.0290660Z fatal: pathspec 'performance_history.json' did not match any files`  (=2026-12-22 07:23:51 EST)
- `2026-12-22T12:23:51.2223199Z [main 4d3614f2ef3]  Auto: Self-optimized trading cycle - 2026-12-22 12:23 UTC`  (=2026-12-22 07:23:51 EST)
- `2026-12-22T12:23:51.2223806Z  2 files changed, 12 insertions(+), 6 deletions(-)`  (=2026-12-22 07:23:51 EST)
- `2026-12-22T12:23:55.5930937Z Pushed successfully on attempt 1`  (=2026-12-22 07:23:55 EST)

1. The bot ran on the FREE_DATA feed with 0 trades (no signals) and logged `Insufficient trades (0) for risk adjustment`; that is an explicit no-trade state, not a hidden exception.
2. It committed `4d3614f2ef3` (2 files, 12 insertions, 6 deletions) and pushed on attempt 1. Real side effect exists.
3. The `fatal: pathspec` line comes from `git add performance_history.json || true` in the `Commit results` step; `performance_history.json` does not exist and upload-artifact reported only 2 files. The `|| true` masks the missing path, but the real outputs did commit, so this is a dead reference (D4), not a lost output.

### 6 ml-model-autotraining.yml - run 51059843510 - GREEN_VERIFIED

- `2026-12-22T12:45:25.6082518Z -rw-r--r-- 1 runner runner 57344 Dec 22 12:45 forward_tracking.db`  (=2026-12-22 07:45:25 EST)
- `2026-12-22T12:45:25.6508429Z Total resolved signals: 35`  (=2026-12-22 07:45:25 EST)
- `2026-12-22T12:45:25.6509005Z New signals (last 6h): 35`  (=2026-12-22 07:45:25 EST)
- `2026-12-22T12:45:25.6509474Z Insufficient data: 35/50 signals`  (=2026-12-22 07:45:25 EST)
- `2026-12-22T12:45:25.6509974Z Needs training: False`  (=2026-12-22 07:45:25 EST)
- `2026-12-22T12:45:25.8559516Z No files were found with the provided path: reports/shap_summary_*.png`  (=2026-12-22 07:45:25 EST)
- `2026-12-22T12:45:25.8846269Z Training not needed. Skipping.`  (=2026-12-22 07:45:25 EST)

1. The workflow downloaded `forward_tracking.db` (57,344 bytes) from the latest successful `forward-tracking-v2` artifact, counted 35 resolved signals and 35 new signals, then evaluated `if total_resolved >= 50:` in the live workflow: 35 < 50, so it printed `Insufficient data: 35/50 signals` and `Needs training: False`.
2. The train/commit steps are gated on `steps.check.outputs.needs_training == 'true'`, so they were skipped and the `Skip notification` step printed `Training not needed. Skipping.`. This is a correct no-op at the configured threshold, not a failure; no commit side effect is expected on this run.
3. The `reports/shap_summary_*.png` upload step (`if: always()`, `if-no-files-found: ignore`) correctly reported no files. File dating: last commit `ba7786c7be` 2026-12-14T11:27:56Z, before the run.

### 7 momentum-tracker.yml - run 51102345209 - GREEN_VERIFIED

- `2026-12-22T15:57:17.4664522Z 2026-12-22 15:57:17,466 [alpha_engine.momentum_tracker] INFO: Fetched 740 USDT tickers from Binance (data-api)`  (=2026-12-22 10:57:17 EST)
- `2026-12-22T15:57:17.4738857Z 2026-12-22 15:57:17,473 [alpha_engine.momentum_tracker] INFO: Saved 2 momentum picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/momentum_tracker_picks.json`  (=2026-12-22 10:57:17 EST)
- `2026-12-22T15:57:17.4753296Z   Pairs scanned: 740`  (=2026-12-22 10:57:17 EST)
- `2026-12-22T15:57:17.4753720Z   Active picks:  2`  (=2026-12-22 10:57:17 EST)
- `2026-12-22T15:57:17.6934890Z [main 78cd23a9] MOMENTUM TRACKER [2026-12-22 15:57 UTC] - 2 active picks [skip ci]`  (=2026-12-22 10:57:17 EST)
- `2026-12-22T15:57:17.6935627Z  1 file changed, 1074 insertions(+), 1069 deletions(-)`  (=2026-12-22 10:57:17 EST)
- `2026-12-22T15:57:24.2793112Z Pushed successfully on attempt 1`  (=2026-12-22 10:57:24 EST)

1. Fetched 740 USDT tickers from Binance data-api, found 2 persistent-momentum coins (`LAYERUSDT`, `MEMEUSDT`), generated 2 BUY picks, saved them and committed `78cd23a9` (`1 file changed, 1074 insertions(+), 1069 deletions(-)`), pushed on attempt 1. No error or warning lines in the log.

### 8 signal-engine.yml - run 51098786341 - SILENT_FAILURE (changed from GREEN_VERIFIED)

- `2026-12-22T15:42:02.6177941Z 2026-12-22 15:42:02,617 [INFO] fetch_klines(BTCUSDT,1h,250): 250 bars from binance_spot_klines:data-api`  (=2026-12-22 10:42:02 EST)
- `2026-12-22T15:43:55.7502668Z 2026-12-22 15:43:55,749 [INFO] Scan complete: 0 new picks, 3 total active`  (=2026-12-22 10:43:55 EST)
- `2026-12-22T15:43:57.1104257Z 2026-12-22 15:43:57,110 [INFO] SignalEngine: 0/3 picks pushed to audit trail`  (=2026-12-22 10:43:57 EST)
- `2026-12-22T15:43:57.4071237Z [main c2b8cd92] Signal Engine scan [2026-12-22 15:43 UTC] 3 active picks [skip ci]`  (=2026-12-22 10:43:57 EST)
- `2026-12-22T15:43:57.4072020Z  4 files changed, 49 insertions(+), 49 deletions(-)`  (=2026-12-22 10:43:57 EST)
- `2026-12-22T15:44:07.5507140Z Pushed successfully on attempt 1`  (=2026-12-22 10:44:07 EST)

1. The scan half worked: it fetched 250 1h bars for 21 symbols through the data-api source (while fapi/spot api endpoints logged geo-block skips), printed `Scan complete: 0 new picks, 3 total active`, and committed `c2b8cd92` (4 files changed, 49 insertions, 49 deletions), pushed on attempt 1.
2. The named step `Push Signal Engine picks to Audit Trail` ran `python crypto_signal_engine/audit_push.py 2>&1 || echo "Signal Engine audit push failed (non-fatal)"` and logged `SignalEngine: 0/3 picks pushed to audit trail` - zero of the three active picks reached the audit trail, with no error.
3. Cause, verified against main this tick: `crypto_signal_engine/audit_push.py::normalize()` reads `p.get("entry_price", 0)` and `p.get("timestamp", "")`, but the live `crypto_signal_engine/data/active_picks.json` entries carry `entry` and `opened_at` (no `entry_price`, no `timestamp`). Running the fetched `normalize()` on all 3 picks gives `entry_price=0` and `timestamp=''`; running the fetched `audit_trail/recorder.py::_validate_pick()` on them returns `entry_price must be > 0, got 0.0` for BNBUSDT, BTCUSDT and ETHUSDT. `record_raw_pick()` then returns `None` from `except Exception: conn.rollback(); return None` without logging anything. Thus the audit-trail write can never succeed for any Signal Engine pick, while the workflow stays green and the step is wrapped in `|| echo`.
4. Verdict is SILENT_FAILURE for the row because a named producer step does none of its job on every run and is masked by both the catch-all exception handler and the `|| echo` wrapper. The primary scan side effect is real and is recorded above; D1 proposes the owner fix (normalize `entry`/`opened_at`, log validation failures, exit non-zero).

## Defects / content notes surfaced (no workflow edits made this tick)

1. **D1 - `signal-engine.yml` audit-trail push is a permanent silent no-op (this is the SILENT_FAILURE verdict).** `audit_push.py::normalize()` uses `entry_price`/`timestamp`; `crypto_signal_engine/data/active_picks.json` uses `entry`/`opened_at`. Local check: all 3 picks -> `entry_price must be > 0, got 0.0`; `record_raw_pick` catches the validation failure (returns None) with no log. The step command also appends `|| echo "Signal Engine audit push failed (non-fatal)"`. Fix both the field mapping and the masking.
2. **D2 - `index-creator-content.yml` Check Results arithmetic is broken and prints the wrong total.** The step's `grep -o '"content_added":[0-9]*'` matches nested per-creator fields, making `ADDED` multi-line; bash prints `arithmetic syntax error in expression (error token is "0` and `Total new content added: 0` while the API payloads show 2 added (batch 1: 15 processed/2 added, batch 2: 13/0, batches 3-5: 0/0; all ok:true, 0 errors). The job still exits 0. Batches 3-5 also request offsets 30/45/60 past `total_creators_in_db=28`, so 3 of 5 API calls are guaranteed empty. Use a JSON parser for the top-level fields and fail on non-200/non-ok.
3. **D3 - `live_trading.yml` cannot feed two of its three strategies on GitHub-hosted runners.** 31 `HTTP 451 (geo-blocked)` lines; `shared/binance_api.py::_venue_fallback` only covers `/fapi/v1/fundingRate` and `/fapi/v1/premiumIndex` (5 `served from okx` lines), not `/fapi/v1/depth`, `/fapi/v1/forceOrders` or `/fapi/v1/ticker/24hr`. `get_order_book()`/`get_liquidation_data()` return None, so `OrderBookImbalance` and `LiquidationCatcher` can never signal; this run had `Total Trades: 0`. Add OKX/Bybit fallbacks for those paths or move the workflow back to a non-geo-blocked runner. Separately, `live_trading_bot.py` contains no exchange order request (only data GETs and in-memory `Portfolio.open_position`), so "Live Trading Bot" is a paper simulator despite the `BINANCE_API_KEY`/`BINANCE_SECRET` env - owner should confirm that is intended.
4. **D4 - `self_optimizing_trading.yml` references a file it never creates.** `Commit results` runs `git add performance_history.json || true`; the run logged `fatal: pathspec 'performance_history.json' did not match any files` and upload-artifact uploaded 2 files (the path list includes the missing file too). Commit `4d3614f2ef3` still landed 2 files; remove the dead path from the commit and upload steps or actually produce it.
5. **D5 - `ml-model-autotraining.yml` is a correct no-op at 35/50 signals.** It printed `Insufficient data: 35/50 signals`, `Needs training: False`, `Training not needed. Skipping.`; no training or commit this run, and the `reports/shap_summary_*.png` upload (`if: always()`, `if-no-files-found: ignore`) reported no files. Not a defect; noted so the green badge is not read as "model retrained".
6. **D6 - `hub-sync.yml` has a stale schedule comment** (`# Every hour at :22` beside cron `'6 * * * *'`) and exported 0 winning combos this run (the `combo_results` query returned no rows); the only committed change was the timestamped `winning_combos.json` (1 insertion, 1 deletion).

## Score of this batch

8/8 rows have a run id resolved from the workflow's own runs endpoint and at least one verbatim, timestamped runtime log line. All eight cited runs concluded `success` at GitHub level. Log scan: zero `##[error]` annotations and zero `Traceback` lines in all eight logs. Verdict changes: 1 (`signal-engine` GREEN_VERIFIED -> SILENT_FAILURE on run 51098786341). Unchanged with fresh evidence: `hub-sync` GREEN_VERIFIED (51092274132), `index-creator-content` GREEN_VERIFIED (50966635556), `live_trading` GREEN_VERIFIED (51053915299), `non-crypto-ab-test` GREEN_VERIFIED (51093297892), `self_optimizing_trading` GREEN_VERIFIED (51056083954), `ml-model-autotraining` GREEN_VERIFIED (51059843510), `momentum-tracker` GREEN_VERIFIED (51102345209).

## Remaining badge-only backlog

Re-measured this tick from `data/workflows.json`: 466 rows, 376 `GREEN_VERIFIED`; 168 active + schedule + `GREEN_VERIFIED` rows carry no 11-digit run id in `verdict_note`; 52 of those 168 are named somewhere in the existing `reviews/` documents and 116 are not. The 8 rows above are from the 116 and are now documented; ~108 of the uncovered rows remain for the next ticks. The `data/workflows.json` stubs are generator-owned and were not edited, so their `verdict_note` text still lacks run ids.

## Queue re-check (facts as of this tick, read-only)

- Open PRs on `eltonaguiar/findtorontoevents_antigravity.ca`: 0 (`gh pr list --state open` returns `[]`).
- Open issues: 1 - #2469 `[CI] GitHub Actions failure digest` (updated 2026-12-22T14:47:29Z, 12 comments). The other issues named in the seed queue (#1917, #1984, #1972, #1966, #1931, #1843) remain CLOSED.
- No workflow YAML edited; no branch/PR in the application repo; no issue commented on.

## What this tick did NOT do

- Did not edit any workflow YAML in the application repo, did not open or merge any PR, did not comment on #2469 or reopen any closed issue.
- Did not edit `data/*.json` (generator-owned) or any `meta.json`; verdicts live in this review document only.
- Did not fix any of the defects D1-D4; they are recorded with file/function references for an owner fix.
- Did not dispatch any workflow, did not touch host cron/scheduled tasks.

## COMS

Note published to topic `notes/2026-12-22/hermes-deepseek-flash-badge-batch-38-1124` with retain=True, qos=1. Verified by a fresh subscriber's retained read-back at 2026-12-22 11:26:26 EST: 3058 bytes, byte-identical to the published payload, sha256 `c1caabfaf287f7171d0c1c320b5f22f5d02e4df4e7d7fcad41660feb1100e2bb`.
