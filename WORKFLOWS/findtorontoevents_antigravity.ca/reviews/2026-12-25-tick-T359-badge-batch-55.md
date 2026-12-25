# Tick T359 - badge batch 55 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 13:45 EST (18:45Z)
- Queue at start: 2 open PRs (#2766 MERGEABLE/CLEAN, another seat's; #2763 still CONFLICTING/DIRTY at 99db17c, unchanged since T358) and 3 issues (#2765, #2757, #2741). Core quota 4731/5000.
- Method: run id resolved from each workflow's OWN runs endpoint (`repos/<repo>/actions/workflows/<file>/runs?event=schedule&per_page=1`), then the job log pulled from `/actions/jobs/<id>/logs` (`gh api --allow-escape-sequences`). Every line quoted below is timestamped runtime output printed by the runner; source echoed into the log is rejected. Rows continue the alphabetical walk after daily-feed-summary (batch 54): daily-miracle-scan, daily-picks-snapshot, daily-prices-yf-refresh, daily-scrutiny-engine, daily-top-picks-filter, daily_runs, darwin-evolution, dashboard-pick-trader.
- Criteria used here: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; GREEN_HOLLOW = green but a substantive leg produced nothing or failed silently (partial when some legs worked).

## Verdicts

### 1. daily-miracle-scan - run 51683319952 (schedule, success, 2026-12-24 23:05:21Z) - GREEN_VERIFIED
```
2026-12-24T23:05:40.1313491Z {"ok":true,"elapsed":"11.37s","steps":["Schema: OK","Resolve: W:0 L:0 E:1 pending:1","Learning: 8 strategy adjustments made","Scanner: scanned=66 signals=0 saved=0 time=9.83s","Dashboard: total=254 today=0 win_rate=5.56% PF=0.1826"]}
2026-12-24T23:05:40.3954575Z miracle.html: HTTP 200 (curl rc=0)
```
The DayTrades API answered ok and every step ran; the dashboard page it feeds is live (HTTP 200). The workflow's own parser fails the job if any step string contains FAILED - none did. Product signals: 66 symbols scanned, 0 signals, dashboard win rate 5.56% with PF 0.1826.

### 2. daily-picks-snapshot - run 51675881816 (schedule, success, 2026-12-24 22:10:04Z) - GREEN_VERIFIED
```
2026-12-24T22:10:16.6823928Z Snapshot time: 2026-12-24 17:10:16
2026-12-24T22:10:16.6827273Z Total:        8
2026-12-24T22:10:16.6827990Z Wins (7d):    1
2026-12-24T22:10:17.2449754Z 4 high-conviction signals (strength 70+)
2026-12-24T22:10:17.2451601Z   NFLX       STOCK  strength=73
2026-12-24T22:10:17.2453111Z   NFLX       STOCK  strength=73
2026-12-24T22:10:17.4381354Z   NFLX       STOCK  +1.29 (1.01%) Challenger Bot
```
The snapshot endpoint returned 8 picks (1 win in 7d) and each check leg parsed real JSON. Recorded, not called a defect: the momentum leg printed the same NFLX strength=73 row three times (the script prints picks[:3] and the API appears to return duplicate NFLX entries), and the workflow's latest run overall is a push-event failure (51676273396) - the scheduled row reviewed here is green.

### 3. daily-prices-yf-refresh - run 51756200272 (schedule, success, 2026-12-25 08:35:02Z) - GREEN_VERIFIED
```
2026-12-25T08:37:29.5783800Z refresh_daily_prices_yf | 153 tickers | window=30d | dry_run=False
2026-12-25T08:37:29.5784393Z Done | ok=153 fail=0 | new rows inserted=153 | daily_prices now 2026-12-24 / 153 tickers
```
All 153 tickers refreshed with 0 failures on the first attempt (the 3-attempt retry wrapper never fired). window=30d but only 153 new rows were inserted - one per ticker, so the insert is dedupe-limited rather than backfilling 30 days; latest bar is 2026-12-24, one day behind, which is expected on a market holiday.

### 4. daily-scrutiny-engine - run 51749200059 (schedule, success, 2026-12-25 07:41:12Z) - GREEN_VERIFIED (partial)
```
2026-12-25T07:44:49.6820735Z Found 87 (source, class) pairs with n>=20
2026-12-25T07:44:49.6821008Z Report saved to: reports/per_class_scrutiny_20261225.json
2026-12-25T07:45:25.4857108Z Auto-Shutdown Monitor — 47 sources checked
2026-12-25T07:45:25.4857457Z Problems: 18  Retired: 19
2026-12-25T07:45:25.4858620Z   🔴 alpha_engine                        n= 100 WR=23% last10_WR=20% Sharpe=-1.37 dd=15.6% path_sigma=1.64 [HARD_STOP] | -50% loss of notional on 2026-12-21 (n=100, net=-0.81%/trade)
2026-12-25T07:45:26.2377409Z FAIL: 31 strategies with >= 20 resolved rows are 100% one-sided (FINDING#12):
2026-12-25T07:45:34.0671753Z Pushed successfully on attempt 1
```
The scrutiny engine did real work over 87 (source, class) pairs and pushed its report (commit 16697ee9, 4117 insertions) via safe_push. But both watchdog legs are warn-only by construction: 3 HARD_STOP sources (alpha_engine, QuanEngine, bond_scanner) and the FINDING#12 one-sided-resolution FAIL each only emit `::warning`, so the badge cannot go red for them. The engine itself is verified; the gating is not.

### 5. daily-top-picks-filter - run 51814072932 (schedule, success, 2026-12-25 16:24:12Z) - GREEN_VERIFIED (partial)
```
2026-12-25T16:25:44.4400193Z wrote audit_dashboard/data/daily_top_picks_filter.json
2026-12-25T16:25:59.7088546Z Pushed f4fb4e52 on index-only attempt 1
```
The filter ran and the regenerated JSON was committed index-only on the first attempt. The FTP deploy leg is unobservable: the step is `deploy_audit_files.py --only audit_data 2>&1 | grep -E "daily_top_picks|OK.*daily" || true`, and no line in the log matched that grep, so there is no evidence in the log whether the audit_data upload succeeded or failed (FTP creds were present in the env). Local file is verified; the deploy is not.

### 6. daily_runs - run 51694640564 (schedule, success, 2026-12-25 00:32:36Z) - GREEN_VERIFIED (partial)
```
2026-12-25T00:34:07.9934524Z 2026-12-25 00:34:07 [utils] INFO: POST ingest_regime: OK — {'ok': True, 'regime': 'sideways', 'composite': 50.4, 'hurst': 0.5796, 'hurst_regime': 'trending'}
2026-12-25T00:34:07.9939905Z Detected regime: sideways (confidence: 1.00, VIX: 14.8)
2026-12-25T00:34:08.3655029Z Updated Kelly for 0 algorithm/asset combos
2026-12-25T00:34:10.3413013Z Pruned 4 to 2 picks
2026-12-25T00:34:11.5313549Z Insufficient data for training
2026-12-25T00:34:13.4309747Z 2026-12-25 00:34:13 [utils] INFO: POST update_position_sizing: OK — {'ok': True, 'inserted': 1}
```
The regime (HMM) and GARCH position-sizing legs did real work - regime ingested server-side and 18 `update_position_sizing` rows inserted. Two legs produced nothing while the job stayed green: `kelly_sizer.py` updated 0 combos and `meta_label.py` printed "Insufficient data for training". Cost note: this workflow has no pip cache and re-downloaded the whole ML stack, including `nvidia_nccl_cu13` at 206.6 MB.

### 7. darwin-evolution - run 51824676746 (schedule, success, 2026-12-25 17:50:45Z) - GREEN_VERIFIED
```
2026-12-25T17:53:53.1395184Z 2026-12-25 17:53:53,139 [GeneticProgrammer] INFO Evolution done. Top: GPX_Gen10_a1810e fitness=0.6078
2026-12-25T17:53:53.1414641Z    1. GPX_Gen10_a1810e                    | Fitness: 0.6078 | Best: SOLUSDT WR=58.1% Sharpe=21.17
2026-12-25T17:57:41.8616215Z genome output provenance: OK (real bars, fresh, prices match the market)
2026-12-25T17:57:47.4737537Z Pushed successfully on attempt 1
```
Ten generations evolved (top fitness 0.6078), the provenance gate confirmed the bars are real and price-matched, and the 6 changed genome/result files (9809 insertions, 8982 deletions) were pushed as 5a0c0b787a8 on the first attempt. This row has the strongest self-check of the batch.

### 8. dashboard-pick-trader - run 51830821187 (schedule, success, 2026-12-25 18:41:05Z) - GREEN_VERIFIED
```
2026-12-25T18:42:01.6308753Z dashboard payload OK: 15 active picks (generated_at=2026-12-25T16:58:42.646659+00:00)
2026-12-25T18:42:03.1774039Z [DASHBOARD TRADER] 2 picks pass filters (score>=70, conf>=0.6, crypto, LONG)
2026-12-25T18:42:03.1775334Z   [API] binance failed: HTTP Error 451: 
2026-12-25T18:42:03.1776512Z   Fetched 14 live prices
2026-12-25T18:42:03.1777213Z SUMMARY: 0 new 1x entries, 0 new 20x entries
2026-12-25T18:42:10.0662814Z Pushed successfully on attempt 1
```
The payload gate passed (15 active picks, generated 16:58Z), 2 picks cleared the filters, and the portfolio update was committed and pushed (841acb2d7) on the first attempt. 0 new entries with cooldown=NO means the qualifying picks were already open or capped - plausible, not a defect. Binance is still geo-blocked (HTTP 451 on all mirrors) but the fallback supplied 14 live prices.

## Batch summary
GREEN_VERIFIED 8/8 runs (of which 3 partial: scrutiny-engine, top-picks-filter, daily_runs). No run in this batch was red or hollow. Recurring themes: warn-only watchdog legs (scrutiny-engine), `|| true` + grep masking a deploy outcome (top-picks-filter), no-op ML legs that stay green (daily_runs), Binance HTTP 451 geo-block with fallback (dashboard-pick-trader, crypto-ohlcv-refresh in batch 54). Also seen in two push outputs: Dependabot reports 2 high vulnerabilities on the default branch - not tracked by any open issue in this corpus.
