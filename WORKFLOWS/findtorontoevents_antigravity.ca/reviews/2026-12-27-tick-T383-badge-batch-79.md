# Tick T383 - badge batch 79

Run time: 2026-12-27 16:20 EST (2026-12-27 21:20Z)
Scope: 8 workflow rows, alphabetical continuation after `php52-gate` (batch 78). Every row was `active` in the
live registry and had a recent `schedule` run on main, so each got a log review rather than a status-table read.
Verdicts: 8 GREEN_VERIFIED (one carrying a live warning finding).
Method: live `state`/`path` per workflow from `GET /repos/.../actions/workflows/<file>`; run id resolved from each
workflow's own `/actions/workflows/<id>/runs?branch=main`; every log pulled with
`GET /repos/.../actions/runs/<id>/logs` (zip, unzipped in memory) and only timestamped runtime lines quoted -
echoed `run:` blocks, `[command]` lines and git-cleanup boilerplate rejected.

| workflow | run id | state | verdict |
|---|---|---|---|
| pick-data-quality-gate | 52115216522 | active | GREEN_VERIFIED |
| pick-funnel-nightly | 52058017166 | active | GREEN_VERIFIED |
| pick-monitor-30min | 52164746670 | active | GREEN_VERIFIED |
| picks-now-live-pnl | 52166321730 | active | GREEN_VERIFIED |
| picks-now-refresh | 52152829438 | active | GREEN_VERIFIED |
| pod-emission-audit | 52060895303 | active | GREEN_VERIFIED (warning finding) |
| pod-h201-forward-clock | 52017427980 | active | GREEN_VERIFIED |
| polymarket-signals | 52167782004 | active | GREEN_VERIFIED |

## pick-data-quality-gate - 52115216522 - GREEN_VERIFIED
- Latest run 2026-12-27T13:24Z, schedule, success. The gate produced a real verdict over 500 rows:
  - `2026-12-27T13:25:43.6815071Z   "n_total": 500,`
  - `2026-12-27T13:25:43.6824726Z PASS — pick-data-quality gate (500 rows)`
- The step is deliberately non-blocking on the gate's own FAIL (a comment says the 90.6%-missing-provenance measurement made enforcement redden every run), but it hard-fails when the gate crashes instead of reporting: the script greps the output for `"checks"` and exits 1 if absent. Here the checks array is present (mislabels 0/0, missing_provenance_pct 1.6/30, toxic_pct 0.0/40, never_closed_pct 0.0/5), so this green is a reported pass, not a mask.
- Caveat recorded, not observed: because the verdict itself is non-blocking, a future failing verdict would still be green; only a crash is red.
- next_run_must_show: the same JSON block with a populated `checks` array.

## pick-funnel-nightly - 52058017166 - GREEN_VERIFIED
- Latest run 2026-12-27T04:40Z, schedule, success. Real reads, writes, commit and live deploy:
  - `2026-12-27T04:41:03.9248850Z [funnel]  -> 58154 rows`
  - `2026-12-27T04:41:16.8032265Z [main f7498123] Pick funnel nightly refresh 2026-12-27 04:41 UTC [skip ci]`
  - `2026-12-27T04:41:24.9580791Z Pushed successfully on attempt 1`
  - `2026-12-27T04:41:41.1531713Z 28 uploaded, 0 failed, 0 skipped (local missing)`
- The deploy step also verified each URL over HTTP (`OK https://findtorontoevents.ca/audit/data/pick_funnel_90d.json (HTTP 206 ...)`), so the live files were confirmed, not just uploaded.
- Warning worth keeping: `2026-12-27T04:41:09.6500692Z [top_edges] WARN: could not insert into tournament_rating_algorithms: (1062, "Duplicate entry 'audit_blueprint-top_edges_v1-EQUITY' for key 'tournament_rating_algorithms.uq_tra_mpa'")` - a duplicate-key insert in `top_edges.py`; it does not fail the job and the other artifacts were committed.
- Note: several written JSONs are gitignored (`skip (absent): audit_dashboard/data/pick_funnel_today.json`), so they reach the site by FTP, not by commit - the "skip" line is the ignore rule working.

## pick-monitor-30min - 52164746670 - GREEN_VERIFIED
- Latest run 2026-12-27T20:09Z, schedule, success. Priced real picks and committed the report:
  - `2026-12-27T20:10:52.1920291Z Loaded 123 active picks from 3 sources`
  - `2026-12-27T20:11:11.1206948Z   Priced picks: 76 (0 outlier(s) excluded)`
  - `2026-12-27T20:11:11.7809528Z [main c5fff4a9] Pick monitor + price validation 2026-12-27 20:11 UTC [skip ci]`
  - `2026-12-27T20:11:19.3881789Z Pushed successfully on attempt 1`
- The earlier validation step also printed `All picks valid -- no changes needed.` over 87 active picks, so the "no changes" half is a real clean result, and the monitor half priced 76 of 123.

## picks-now-live-pnl - 52166321730 - GREEN_VERIFIED
- Latest run 2026-12-27T20:22Z, schedule, success. It wrote both DB rows and a JSON, committed and deployed:
  - `2026-12-27T20:32:37.2309505Z [live_pnl] wrote 186 current_price/current_pnl_pct rows to DB`
  - `2026-12-27T20:32:37.2310855Z [live_pnl] wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/picks_now_live_pnl.json: 186 priced, avg=-0.16% (+74/-103)`
  - `2026-12-27T20:33:45.2365632Z [main 9b143fa9] chore(picks-now): live PnL refresh 2026-12-27 20:33 UTC [skip ci]`
  - `2026-12-27T20:33:53.9605097Z Pushed successfully on attempt 1`
  - `2026-12-27T20:33:54.5763115Z FTP deploy complete`
- Split adjustments were applied and logged with before/after values, e.g. `[live_pnl] split-adjusted MTUM x4.0000: entry 302.0900 -> 75.5225, pnl -77.7% -> -10.7%` - the PnL is corrected data, not raw yfinance noise.
- The `picks_now.json` files were deliberately NOT overwritten: `2026-12-27T20:33:54.5760379Z SKIP audit_dashboard/data/picks_now.json (picks_now.json not regenerated this run — not overwriting the fresh live copy)` - a guard, not a gap.
- Caveat: the push step is fail-open (`2026-12-27T20:33:45.2407914Z ##[group]Run bash .github/scripts/safe_push.sh || echo "::warning::picks-now data commit push failed — picks_now_live_pnl.json / picks_now_track_record.json stale on the repo side until the next successful push (FTP deploy still ran)"`), so a future push failure would stay green with stale repo-side files; this run pushed on attempt 1.
- Noise, not a defect: dozens of yfinance `DeprecationWarning: 'Ticker.fast_info' is deprecated` lines.

## picks-now-refresh - 52152829438 - GREEN_VERIFIED
- Latest run 2026-12-27T18:31Z, schedule, success. Screener ran, artifacts written, committed and deployed:
  - `2026-12-27T18:32:52.6331050Z wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/audit_dashboard/data/intrabar_sym_dir_fwd.json: 1901 keys`
  - `2026-12-27T18:38:46.8307230Z   (No actionable BUY signals today)`
  - `2026-12-27T18:38:47.4556601Z ✅ Saved 0 picks to DB (8 skipped — already tracked today)`
  - `2026-12-27T18:43:55.5849470Z [main 6a064e5d] chore(picks-now): auto-refresh 2026-12-27 18:43 UTC [skip ci]`
  - `2026-12-27T18:43:58.3973689Z Pushed successfully on attempt 1`
  - `2026-12-27T18:43:58.7055482Z FTP deploy complete`
- 0 saved picks is a legitimate outcome, not a no-op: the screener ran, and 8 candidates were skipped as already tracked today.
- Known environmental limitation: `2026-12-27T18:38:14.9224117Z Geo-blocked (451) on api.binance.com/api/v3/klines; suppressing repeated warnings for this endpoint` - Binance geo-blocks this runner; the code suppresses repeats and the run continues. It reduces coverage for Binance-sourced symbols, so a future "no picks" day should not be read as "no setups" without checking this line.

## pod-emission-audit - 52060895303 - GREEN_VERIFIED (warning finding)
- Latest run 2026-12-27T05:09Z, schedule, success. The audit queried both tables and reported, and its tests pass:
  - `2026-12-27T05:10:13.3689218Z ##[warning]7 of 13 manifest strategies are phantom (0 rows in both tables)`
  - `2026-12-27T05:10:13.3430756Z   PHANTOM POD-CRYPTO-VWAP-REVERSION: vwap_reversion (0 picks, 0 intrabar)`
  - `2026-12-27T05:10:13.9281420Z 11 passed in 0.19s`
- This is an honest warning, not a masked failure: the audit prints the phantom strategies by name (7 of 13 manifest entries have 0 rows in both the picks and intrabar tables) and the job stays green because the warning path is `::warning`, not `::error`. It is a real data finding: those 7 manifest strategies emit nothing. Not opened as an issue this tick - recorded here only.
- next_run_must_show: either fewer than 7 PHANTOM lines or an explicit owner decision that a phantom pod is expected.

## pod-h201-forward-clock - 52017427980 - GREEN_VERIFIED
- Latest run 2026-12-26T22:21Z, schedule, success. It accrued and committed forward rows:
  - `2026-12-26T22:23:07.5702660Z [main a422118d] chore(pod): H-201 forward rows [skip ci]`
  - `2026-12-26T22:23:15.6758954Z Pushed successfully on attempt 1`
- The gate did its job: `2026-12-26T22:23:07.2097665Z 0/2 pods eligible for a verdict. 2 correctly gated — that is the gate working, not a failure.`
- Caveat carried by the run itself: `2026-12-26T22:23:07.0358006Z UNIVERSE CAVEAT (PARTIAL_NON_DELISTING_AWARE): a pass from this run is capped at CANDIDATE_SURVIVORSHIP_FLAGGED -- the count bar is met but the universe is not delisting-aware.` - a pass here is capped at CANDIDATE_SURVIVORSHIP_FLAGGED, because the universe is not delisting-aware. The green does not mean a pod was promoted.

## polymarket-signals - 52167782004 - GREEN_VERIFIED
- Latest completed run 2026-12-27T20:35Z, schedule, success (the newest run 52171737071 was still in progress at review time and was not quoted):
  - `2026-12-27T20:36:12.9300835Z 2026-12-27 20:36:12,929 [INFO] Generated 31 Polymarket probability signals`
  - `2026-12-27T20:36:22.0391278Z 2026-12-27 20:36:22,039 [INFO] Generated 3 Polymarket picks (31 probability + 0 momentum)`
  - `2026-12-27T20:36:22.0395355Z 2026-12-27 20:36:22,039 [INFO] Saved 3 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/polymarket_signals.json`
  - `2026-12-27T20:42:11.6336076Z [main 553d59f1] Prediction market signals 2026-12-27 20:42 UTC [skip ci]`
  - `2026-12-27T20:42:21.7610730Z Pushed successfully on attempt 1`
- Per-symbol data gaps are reported, not hidden: `2026-12-27T20:36:22.0390361Z 2026-12-27 20:36:22,038 [WARNING] All price sources failed for XAUUSD — entry_price/TP/SL will be null` and `[ERROR] $GC=F: possibly delisted; no price data found  (period=1d)` - yfinance's delisting heuristic on futures tickers; the run still produced and committed 3 picks.

## Not done
- No PR, no issue opened, no workflow change, no `meta.json` verdict promotion this tick.
- The pod-emission-audit phantom warning is recorded as a verdict finding only; it would need an issue or a manifest cleanup in a later tick.
- Next tick continues alphabetically after `polymarket-signals`.
