# Tick T354 - badge batch 54 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 11:03 EST (16:03Z)
- Queue at start: 0 open PRs; issues #2757, #2741, #2576. Core quota 4676/5000 remaining.
- Method: run id resolved from each workflow's OWN runs endpoint (`repos/<repo>/actions/workflows/<file>/runs?per_page=1`), then the job log pulled from `/actions/jobs/<id>/logs` (`gh api --allow-escape-sequences`). Every line quoted below is timestamped runtime output printed by the runner; source echoed into the log is rejected. Rows continue the alphabetical walk after cross-aggregator (batch 53): cross-db-audit, crypto-intraday-sim, crypto-ml-tracker, crypto-ohlcv-refresh, crypto-smart-picks, crypto-test-portfolios, crypto-winner-scan, daily-feed-summary.
- Criteria used here: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; GREEN_HOLLOW = green but a substantive leg produced nothing or failed silently (partial when some legs worked).

## Verdicts

### 1. cross-db-audit - run 51738714539 (schedule, success, 2026-12-25 06:20:58Z) - GREEN_VERIFIED
```
2026-12-25T06:22:17.0513211Z INFO Cross-DB audit done. Orphaned live strategies: 774 (real 683, source-scoped 91)
2026-12-25T06:22:18.5825463Z Artifact cross-db-audit-report successfully finalized. Artifact ID 17830072278
```
The audit executed (`python tools/cross_db_consistency.py --max-orphans "700"`) and uploaded `cross-db-audit-report` (19,622 B artifact). Product signal: 683 live strategies have no backtest coverage (91 more are source-scoped). Note 774 orphaned > the `--max-orphans 700` argument while the job stays green - the cap is not enforced as a gate, it only warns.

### 2. crypto-intraday-sim - run 51808748861 (schedule, success, 2026-12-25 15:41:12Z) - GREEN_VERIFIED (partial)
```
2026-12-25T15:42:24.5047954Z   "open_positions": 2,
2026-12-25T15:42:24.5050946Z       "cum_pnl_pct": -10.2565,
2026-12-25T15:45:43.8947001Z Pushed 7a366f808 on index-only attempt 1
```
The one-shot sim ran, the forward bridge applied, and the state JSON landed on main in 7a366f808 (checked: the commit contains `verified_strategies/paper_pilot/crypto_intraday_sim_state.json`). It was an index-only push: the paper log and `reports/forward_observations.jsonl` named in the commit step were not part of that commit - they may simply have been unchanged, so this is recorded rather than called a defect. Product signal: one tracked portfolio is at -10.26% cumulative.

### 3. crypto-ml-tracker - run 51810282816 (schedule, success, 2026-12-25 15:53:42Z) - GREEN_VERIFIED
```
2026-12-25T15:54:37.0774031Z Fetched live prices from CoinGecko for 46 coins
2026-12-25T15:54:37.0787542Z   New picks: 0
2026-12-25T15:54:37.0788199Z   Completed picks: 196
2026-12-25T15:54:37.0788607Z   Win rate: 31.1%
2026-12-25T15:54:37.0789032Z   Total P/L: -343.19%
2026-12-25T15:54:40.4460427Z Pushed successfully on attempt 1
```
The predictor fetched 46 live coins from CoinGecko and scored them; no coin reached the min_score=55 threshold (top score 36.0), so 0 new picks by design of the filter. History was resolved (196 completed) and 6 changed files pushed after rebase. Product signals: win rate 31.1% and total P/L -343.19% on the completed set, and `[PERF] 0 computed` (consistent with 0 active picks, but the perf leg did nothing this run).

### 4. crypto-ohlcv-refresh - run 51788376423 (schedule, success, 2026-12-25 12:55:32Z) - GREEN_VERIFIED (partial)
```
2026-12-25T13:07:26.8138414Z 2026-12-25 13:07:26 [INFO] Done | symbols: 181 success, 48 failed, 0 skipped | total rows upserted: 689
2026-12-25T13:07:26.3931559Z 2026-12-25 13:07:26 [INFO] KuCoin failover succeeded for ZROUSDT (720 bars)
2026-12-25T13:07:27.8422452Z crypto_ohlcv fresh: OK
```
689 rows upserted and the freshness gate passes (latest bar 0.1h). But 48 of 229 symbols got no bars: Binance returns HTTP 451 on all four mirrors (geo-block) and the KuCoin failover only covers symbols KuCoin lists. The failures are loud in the log, not silent, but they are ungated - the job stays green as long as the newest bar overall is fresh.

### 5. crypto-smart-picks - run 51801564354 (schedule, success, 2026-12-25 14:43:18Z) - GREEN_VERIFIED
```
2026-12-25T14:44:08.3389004Z 2026-12-25 14:44:08,338 [INFO] Symbols: 12 | Strategies: 4 portfolios
2026-12-25T14:44:27.9977044Z Signals found: 8
2026-12-25T14:44:35.3498652Z Pushed successfully on attempt 1
```
The scanner ran over 12 symbols with the backtest-derived portfolio weights, emitted 8 long signals, committed both data files and pushed. No masked step.

### 6. crypto-test-portfolios - run 51785602775 (schedule, success, 2026-12-25 12:32:30Z) - GREEN_VERIFIED
```
2026-12-25T12:40:00.3321257Z   Open positions: Conservative=0  Aggressive=0  Neutral=6  Best=1  
2026-12-25T12:40:25.6183424Z Pushed successfully on attempt 3
```
Portfolios were updated and the state/results files pushed. Attempts 1-2 lost a push race on a busy main (`error: failed to push some refs`); attempt 3 rebased and pushed - a retry message is not the verdict, the terminal line is.

### 7. crypto-winner-scan - run 51783642771 (schedule, success, 2026-12-25 12:16:34Z) - GREEN_VERIFIED
```
2026-12-25T12:16:54.4516072Z Pairs scanned: 106
2026-12-25T12:16:54.4518026Z Winners found: 0
2026-12-25T12:16:55.2878195Z Total signals: 617
```
The host endpoint answered this time (106 pairs scanned, 21 candidates deep analyzed - the HTTP 412 mod_security refusal from 2026-12-24 did not recur), but no pair qualified as a winner and the resolve leg found 0 new signals. The leaderboard (617 resolved, 40.7% WR, avg PnL -0.5%) is server-side state. 0 winners could be a quiet market or an over-tight filter - one run cannot tell.

### 8. daily-feed-summary - run 51797541285 (schedule, success, 2026-12-25 14:10:38Z) - GREEN_VERIFIED
```
2026-12-25T14:11:08.6134221Z FTP deploy complete: daily-feed/data/summary.json
2026-12-25T14:11:08.6320096Z Skipping git commit (only on the hour). FTP deploy done.
```
The generator rebuilt summary.json from daily/momentum/sports picks and deployed it by FTPS to findtorontoevents.ca. The git commit is deliberately skipped on non-hour runs, so no repo commit is expected - the FTP deploy is the effect.

## Recorded

- This file: `WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-25-tick-T354-badge-batch-54.md`
- Tally: 8 rows adjudicated - 8 GREEN_VERIFIED (2 with partial coverage noted: crypto-intraday-sim, crypto-ohlcv-refresh), 0 GREEN_HOLLOW.
- Product signals (not CI failures): cross-db-audit 683 uncovered strategies; crypto-ml-tracker WR 31.1% / P/L -343.19%; crypto-intraday-sim -10.26%; crypto-winner-scan 0 winners of 106 pairs; crypto-ohlcv-refresh 48 symbol failures on Binance 451.

## Not done

- No PR review (queue empty), no issue comments, no workflow changes, no branch deletion.
- Verdicts in `meta.json` were not bumped: this batch is evidence written to the review layer, and promotion of a verdict needs the publish chain (INDEX + data/workflows.json agreement) that this tick did not run.
