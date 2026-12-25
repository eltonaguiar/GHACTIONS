# Tick T365 - badge batch 61 (8 rows adjudicated: 8 GREEN_VERIFIED, 0 RED; 3 carry notes)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 17:10 EST (22:10Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`gh run list -R <repo> -w <workflow>.yml --limit 3`), then `gh run view <id> --log` plus `gh run view <id> --json jobs` for per-step conclusions. Every line quoted below is timestamped runtime output; source echoed into the log (ANSI-coloured `^[[36;1m` lines, or lines starting `print(` / `def ` / `from `) was rejected. Rows continue the alphabetical walk after edge-stability-daily (batch 60): ema-retracement-scan, enhanced-ml-crypto, eq-forward-tracker, equities-agent, etf-agent, etf-bond-scanner, etf-forward-tracker, etf-trend-forward-month-end.
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; RED = a real, visible failure in the latest run(s); a green run that hides an error in a live path is reported as GREEN with masked failures, not counted as green.

## Verdicts

### 1. ema-retracement-scan - run 51852753387 (schedule, success, 2026-12-25T21:47:01Z) - GREEN_VERIFIED
All 11 steps success. Only substantive step is an import check:
```
2026-12-25T21:47:56.0701711Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
2026-12-25T21:47:56.0710802Z EMA Retracement strategies loaded: 3
2026-12-25T21:47:56.0711173Z   - ema21_retracement
2026-12-25T21:47:56.0711482Z   - ema50_retracement
2026-12-25T21:47:56.0711757Z   - ema_stack_retracement
2026-12-25T21:47:56.0712173Z Strategy module OK - signals generated via main alpha-engine-live workflow
```
Despite the name "scan", the workflow fetches no market data, generates no signals, writes no state and pushes nothing - it imports the module and asserts 3 strategies load. GREEN for what it does; the badge overstates it (import check, not a scan).

### 2. enhanced-ml-crypto - run 51844910727 (schedule, success, 2026-12-25T20:39:43Z) - GREEN_VERIFIED (with notes)
All 15 steps success. Substantive lines:
```
2026-12-25T20:41:06.2583518Z FEEDBACK TRAINING COMPLETE
2026-12-25T20:55:51.3905352Z Enhanced ML: 28 picks exported to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/ml_crypto_predictor/enhanced_models/live_picks/active_picks.json
2026-12-25T20:55:51.5284840Z [ML REVIVER] DISABLED — fabricated WRs + halted ML layer (ML_AUDIT_2026-07-04). No picks emitted.
2026-12-25T20:55:51.6087753Z Merged 8 reviver picks into active_picks.json (owner=ml_strategy_reviver, duplicates=0, foreign preserved=54, total=62)
2026-12-25T20:56:02.7580018Z error: failed to push some refs to 'https://github.com/eltonaguiar/findtorontoevents_antigravity.ca.git'
2026-12-25T20:56:02.7597488Z Push failed on attempt 1 (ref-lock race), extended backoff 10s...
2026-12-25T20:56:17.4840020Z    982c6b820..7e6e3a267  HEAD -> main
2026-12-25T20:56:17.4840500Z Pushed successfully on attempt 2
```
Real effect: feedback model trained, 28 picks exported, pushed on attempt 2 (attempt 1 lost a ref-lock race - retry message, terminal line is the push). External-data warnings are fail-open: `Binance funding rates failed (451 ...), trying OKX`, `OI fetch failed for LINKUSDT (all sources): 403 ... bybit.com`, `Coinbase premium failed: 'price'`. Note worth an issue: the reviver says DISABLED / "No picks emitted" yet the merger merges 8 reviver picks - it is merging a stale reviver file.

### 3. eq-forward-tracker - run 51734631784 (schedule, success, 2026-12-25T05:48:59Z) - GREEN_VERIFIED
All 11 steps success. Legitimate no-op:
```
2026-12-25T05:49:53.0557137Z no material change - nothing to commit
```
The state file and observations file were unchanged, so the commit step exited 0 without pushing. The push-triggered run 51676256306 at 2026-12-24T22:12:42Z failed - that is the repo-wide push storm window (same for etf-agent 51675961148, etf-bond-scanner 51675984434, etf-forward-tracker 51676079579, etf-trend-forward-month-end 51675996058, equities-agent 51676029376), not this workflow's scheduled row.

### 4. equities-agent - run 51849273522 (schedule, success, 2026-12-25T21:17:04Z) - GREEN_VERIFIED
All 12 steps success. Scanner ran on full data and correctly reported a real-empty market:
```
2026-12-25T21:18:15.5810445Z Equities agent: 0 quality picks from 0 raw
2026-12-25T21:18:15.5811425Z Raw picks       : 0
2026-12-25T21:18:15.5811666Z Quality picks   : 0
2026-12-25T21:18:15.5832138Z ##[warning]0 raw picks on healthy data (36/36 symbols loaded) — real-empty market, not a data failure
2026-12-25T21:18:23.4690472Z    88cc3a6fe..ce600f2c5  HEAD -> main
2026-12-25T21:18:23.4690950Z Pushed successfully on attempt 1
```
The fail-open guard did its job: 36/36 symbols loaded, so this is an empty market, not a fetch failure; the zero-pick results file was still committed and pushed. hub-vintage-guard and source-reversion-guard both OK.

### 5. etf-agent - run 51799533408 (schedule, success, 2026-12-25T14:26:43Z) - GREEN_VERIFIED
All 11 steps success. Substantive output and a push:
```
2026-12-25T14:28:00.1541119Z ETF agent: 1 quality picks from 9 raw
2026-12-25T14:28:07.3991908Z    b58c9d771..f839c766a  HEAD -> main
2026-12-25T14:28:07.3992238Z Pushed successfully on attempt 1
```
Context (source-echoed comment, not evidence): the script records ETFs 41.7% WR (5/12 closed), -11.41% PnL, PF 0.34, root cause "ETF picks used stock TP/SL (8%/5%), way too wide for diversified baskets".

### 6. etf-bond-scanner - run 51800410037 (schedule, success, 2026-12-25T14:33:50Z) - GREEN_VERIFIED
All 20 steps success. Picks produced, committed, pushed, artifact uploaded:
```
2026-12-25T14:35:26.0759529Z 2026-12-25 14:35:26,075 [__main__] INFO: Saved 15 ETF picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/scanner_output/active_picks_etf.json
2026-12-25T14:35:26.0840416Z 2026-12-25 14:35:26,083 [__main__] INFO: Merged 15 ETF picks into /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/active_picks.json (total: 101)
2026-12-25T14:35:27.0180541Z [main c0c122a8] chore: ETF scanner picks merge [skip ci]
2026-12-25T14:35:34.0571394Z Pushed successfully on attempt 1
2026-12-25T14:35:35.1813514Z Artifact etf-picks-317 has been successfully uploaded! Final size is 2043 bytes. Artifact ID is 17854710514
```

### 7. etf-forward-tracker - run 51734052768 (schedule, success, 2026-12-25T05:44:17Z) - GREEN_VERIFIED
All 11 steps success. Index-only push of the paper-tracker state:
```
2026-12-25T05:45:26.7772807Z fetched origin/main in 2s (blobless, depth=1)
2026-12-25T05:45:30.1342610Z Pushed f67fd394c on index-only attempt 1
```
A DeprecationWarning from tools/etf_forward_tracker.py:49 (pandas) is logged but does not affect the run.

### 8. etf-trend-forward-month-end - run 51680477135 (schedule, success, 2026-12-24T22:43:54Z) - GREEN_VERIFIED
All 15 steps success. Real work, then a legitimate no-op commit:
```
2026-12-24T22:45:01.3361774Z rows appended: 25100  failed: 0
2026-12-24T22:45:01.5674979Z   months recorded: 1  (earliest CONFIRM needs ~60; verdicts are checkpoint-only)
2026-12-24T22:45:02.3886630Z Ledger unchanged — nothing to commit
```
25100 rows appended with 0 failures; the ledger was already committed by an earlier step, so the final commit step had nothing to do. Note it can only ever produce checkpoint output for now: 1 month recorded against ~60 needed for the earliest CONFIRM. Latest run is from 2026-12-24 because this is a month-end cadence workflow.

## Batch summary

- 8 rows, all latest scheduled runs success, all steps success/skipped (checked via `--json jobs`, not just the badge).
- 8 GREEN_VERIFIED; none RED this batch.
- Notes recorded, not filed as issues: enhanced-ml-crypto merges 8 stale reviver picks while logging the reviver as DISABLED; ema-retracement-scan is an import check despite its name.
- The 2026-12-24T22:10-22:12Z push-triggered failures across six of these workflows are the repo-wide push storm, not per-workflow defects.
