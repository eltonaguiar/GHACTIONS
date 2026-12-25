# Tick T352 - badge batch 52 (8 scheduled rows adjudicated)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 10:05 EST (15:05Z)
- Queue at start: 0 open PRs; issues #2757, #2741, #2576.
- Method: run id resolved from each workflow's OWN runs endpoint (`repos/<repo>/actions/workflows/<file>/runs?per_page=1`; ci-tests resolved with `?event=schedule&per_page=1` because its newest run was a push), then the job log pulled from `/actions/jobs/<id>/logs` (`gh api --allow-escape-sequences`). Every line quoted below is runtime output printed by the runner (timestamped), not source echoed into the log; `echo "::error::..."` lines that only exist in the step script were rejected. Rows walked alphabetically, continuing after check-streamer-status from batch 51.

## Verdicts

### 1. ci-tests - run 51784576047 (schedule, success, 2026-12-25 12:24Z) - GREEN_VERIFIED
8 jobs: interpreter sentinel (3.11), six test shards (3.11/3.12 x 3), coverage ratchet (gating). Every shard has a real pytest summary:
```
2026-12-25T12:24:54.9272773Z 103 passed in 0.65s
2026-12-25T12:29:47.6808931Z 5465 passed, 482 skipped, 30 deselected, 9 warnings in 223.33s (0:03:43)
2026-12-25T12:29:39.2623155Z 5465 passed, 482 skipped, 30 deselected, 12 warnings in 238.26s (0:03:58)
2026-12-25T12:27:59.3179094Z 3277 passed, 16 skipped, 22 deselected, 1 xpassed, 4 warnings in 128.21s (0:02:08)
2026-12-25T12:30:30.5449925Z 3277 passed, 16 skipped, 22 deselected, 1 xpassed, 25 warnings in 276.29s (0:04:36)
2026-12-25T12:31:28.5149289Z 4126 passed, 33 skipped, 35 deselected, 2 xfailed, 1 warning in 330.34s (0:05:30)
2026-12-25T12:31:49.0289709Z 4126 passed, 33 skipped, 35 deselected, 2 xfailed, 4 warnings in 348.93s (0:05:48)
2026-12-25T12:33:54.7707077Z coverage 17.83% (83271/466916 lines) · baseline 8.22% · tolerance 0.10pp · PASS (+9.61pp)
```
The coverage job really downloaded 3 shard artifacts (all SHA256 digests matched their expected values) and ratcheted against the baseline. Caveats: 1 `xpassed` in each 3.11/3.12 shard 2 pair; the ratchet passes by +9.61pp over baseline, which is large enough that the 8.22% baseline looks stale rather than the suite having doubled in coverage - not a failure, but the baseline deserves a refresh decision.

### 2. claude-gainer-ml-live - run 51799318700 (schedule, success) - GREEN_HOLLOW (partial)
```
2026-12-25T14:30:17.8276255Z [SCAN] Klines: 122 exchange, 71 sparkline, 1 failed (of 200 coins)
2026-12-25T14:30:17.8292199Z [PICKS] 0 new picks (77 total)
2026-12-25T14:30:17.8293153Z [BRIDGE] Failed to write predictions: [Errno 2] No such file or directory: '/home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/claude_gainer_ml/data/gainer_predictions.json'
2026-12-25T14:30:18.0140184Z /home/runner/work/_temp/3bea1918-7c4b-41bd-8276-246fdaeaaccf.sh: line 2: scanner: command not found
2026-12-25T14:30:18.0351143Z Wrote 72 resolved picks to updates/data/antigravity_ml_pick_history.json
2026-12-25T14:30:24.8288966Z Pushed successfully on attempt 1
```
The scan fetched klines (122 exchange + 71 sparkline of 200 coins) and the resolution leg wrote 72 resolved picks, but two legs did no work while the run stayed green: the predictions bridge failed to write (missing `claude_gainer_ml/data/` dir - `data/` is gitignored, so a fresh checkout lacks it), and a step invoked `scanner` as a bare command (`command not found`) instead of a module/script path. The 313-prediction bridge write in the tracker row below proves the bridge can work when the dir exists; this workflow's bridge is broken.

### 3. claude-gainer-short-term - run 51801769560 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T14:46:01.2655523Z 2026-12-25 14:46:01 [INFO]   SIGNAL [1h]: AVAXUSDT LONG via obv_support_divergence (conf: 66%)
2026-12-25T14:46:01.2701917Z 2026-12-25 14:46:01 [INFO]   SIGNAL [1h]: LINKUSDT LONG via obv_support_divergence (conf: 69%)
2026-12-25T14:46:20.5969549Z 2026-12-25 14:46:20 [INFO]   SCAN COMPLETE — 2 picks in 26.0s
2026-12-25T14:46:26.8832138Z Pushed successfully on attempt 1
```
Real signals from the strategy engine, committed and pushed on the first attempt. Caveat: `remote: GitHub found 2 vulnerabilities ... (2 high)` on the default branch - a repo-level Dependabot notice, not this workflow's output.

### 4. claude-gainer-tracker - run 51790033275 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T13:16:09.1151940Z [PREDICT] Running ensemble predictions...
2026-12-25T13:16:09.1159767Z [PICKS] 0 new picks (77 total)
2026-12-25T13:16:09.1160316Z [BRIDGE] Wrote 313 predictions to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/claude_gainer_ml/data/gainer_predictions.json
2026-12-25T13:16:10.3018688Z [RETRAIN] 15 days since last training — RETRAIN NEEDED
2026-12-25T13:16:20.9938229Z No DISCORD_WEBHOOK_FRESHPICKS set, skipping
```
The ensemble ran, the bridge wrote 313 predictions, and the 15-day-old model triggered a retrain (`[STEP 3] Retraining model...`). The `schedule-fields / resolve` job set all 10 outputs (`minute` ... `valid`); the third job (160109102182) is `skipped` and its log is a 404 - skipped jobs have no log, so it carries no evidence either way. Caveat: 0 new picks (77 total) and no FreshPicks webhook configured, so nothing was notified.

### 5. claudes-test-portfolios - run 51802384771 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T14:51:24.8726833Z [main 1ca81deb4] chore(claudes-test): update portfolio state [skip ci]
2026-12-25T14:51:31.2364261Z Pushed successfully on attempt 1
2026-12-25T14:51:32.1870991Z Uploaded to findtorontoevents.ca/audit/claudes_test.html
2026-12-25T14:51:32.1871560Z Uploaded data/claudes_test_state.json (2942834B)
2026-12-25T14:51:32.1871950Z Uploaded data/claudes_test_dashboard.json (1099494B)
2026-12-25T14:51:32.1872434Z Uploaded to tdotevent.ca/audit/claudes_test.html
```
Portfolio state committed, pushed on attempt 1, and the page plus both JSON payloads deployed to both FTP targets. Note the runner is the self-hosted gx10 (`/home/eaguiar2015/gx10-runner-3/...`), not a GitHub-hosted runner.

### 6. clean-ledger-v2-rebuild - run 51782922758 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T12:12:27.6126361Z   signal_recorder: 431 → 195 CLEAN
2026-12-25T12:12:27.6163376Z AT_PICK_OUTCOMES_V2 SUMMARY
2026-12-25T12:12:27.6169504Z   CRYPTO: 38,277 picks, 11827W/17856L, WR=39.84%
2026-12-25T12:12:27.9867068Z v2 rows=63693 max=2026-12-25 10:30:11 | source max=2026-12-25 10:30:11
```
Real dedupe work across tables (signal_recorder 431→195, aggregated_picks 197→60, copy_trader_highscore 154→9, ...) and a v2 ledger of 63,693 rows whose max(resolved_at) matches the source table exactly - no lag. No push line is expected here: the workflow definition contains no commit/push step (it rebuilds the DB, not the repo).

### 7. coinglass-scanner - run 51800509911 (schedule, success) - GREEN_HOLLOW (partial)
```
2026-12-25T14:37:30.5985123Z 2026-12-25 14:37:30,598 WARNING Price fetch failed for TAOUSDT from all sources
2026-12-25T14:37:37.6921362Z 2026-12-25 14:37:37,691 INFO Wrote 0 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/coinglass_strategies/data/active_picks.json
2026-12-25T14:37:37.6922501Z 2026-12-25 14:37:37,691 INFO Generated 0 picks
2026-12-25T14:37:37.8062122Z 2026-12-25 14:37:37,806 [INFO] coinglass_strategies.audit_push: Reconciled 0 closed trades to audit trail
2026-12-25T14:37:50.5201913Z remote: warning: File coinglass_strategies/data/coinglass.db is 75.63 MB; this is larger than GitHub's recommended maximum file size of 50.00 MB
2026-12-25T14:37:50.5204724Z Pushed successfully on attempt 1
```
Nothing was produced this tick: 0 picks generated, 0 trades reconciled, and 33 price-fetch failures across 18 unique symbols (TAOUSDT, RENDERUSDT, ICPUSDT, ETCUSDT, ...) - the price feed was degraded for the whole run. Green here means "the pipeline ran and pushed", not "the scanner found anything". Second, measured concern: the run commits a 75.63 MB SQLite file every cycle, over GitHub's 50 MB warning threshold.

### 8. commodities-agent - run 51771187518 (schedule, success) - GREEN_VERIFIED
```
2026-12-25T10:34:28.4815220Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
2026-12-25T10:34:31.9182120Z Commodities agent: 0 quality picks from 3 raw
2026-12-25T10:34:31.9184842Z Performance note: Live WR: 55.6% (10/18 closed), PF 1.06, +0.86% PnL — ONLY profitable non-crypto category
2026-12-25T10:34:32.4384912Z COMMODITY_COT_CONTRARIAN backtest: weeks=104 signals=13 WR=30.8% (W4/L9, TP8% SL5% horiz4w)
2026-12-25T10:34:40.6194111Z live picks emitted: 7
2026-12-25T10:34:48.2034104Z Pushed successfully on attempt 1
```
Both legs did real work: the commodities agent filtered 3 raw picks to 0 quality, and the COT-contrarian pilot ran a 104-week backtest and emitted 7 live signals that were saved and pushed on attempt 1. Caveats: `BINANCE_FUTURES_DISABLED=True` this session (the ping failed), 0 quality picks, and the COT pilot's own backtest WR is 30.8% (13 signals) - the pilot is not yet an edge.

## Summary

| row | run | verdict |
|---|---|---|
| ci-tests | 51784576047 | GREEN_VERIFIED |
| claude-gainer-ml-live | 51799318700 | GREEN_HOLLOW (partial) |
| claude-gainer-short-term | 51801769560 | GREEN_VERIFIED |
| claude-gainer-tracker | 51790033275 | GREEN_VERIFIED |
| claudes-test-portfolios | 51802384771 | GREEN_VERIFIED |
| clean-ledger-v2-rebuild | 51782922758 | GREEN_VERIFIED |
| coinglass-scanner | 51800509911 | GREEN_HOLLOW (partial) |
| commodities-agent | 51771187518 | GREEN_VERIFIED |

6 verified, 2 hollow. Nothing was demoted to SILENT_FAILURE this batch. Not done this tick: no PR review (queue empty), no issue comments, no workflow changes, no branch deletion.
