# Tick T364 - badge batch 60 (8 rows adjudicated: 6 GREEN_VERIFIED, 1 GREEN with masked failures, 1 RED zero-job)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 16:36 EST (21:36Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`gh run list -R <repo> -w <workflow>.yml --limit 4`), then `gh run view <id> --log` plus `gh run view <id> --json jobs` for per-step conclusions. Every line quoted below is timestamped runtime output; source echoed into the log (ANSI-coloured `^[[36;1m` lines, or lines starting `print(` / `def ` / `from `) was rejected. Rows continue the alphabetical walk after dispatch-registry-changed (batch 59): dna-mutation-cycle, dna_strategy_pipeline, docroot-retire, dxy-state-update, dynamic-alpha-engine, dynamic-universe, edge-decay-check, edge-stability-daily.
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; RED = a real, visible failure in the latest run(s); a green run that hides an error in a live path is reported as GREEN with masked failures, not counted as green.

## Verdicts

### 1. dna-mutation-cycle - run 51730508488 (schedule, success, 2026-12-25 05:16:03Z) - GREEN_VERIFIED
```
2026-12-25T05:16:47 [DNA] Found 3 mutation candidates (<40% WR)
2026-12-25T05:16:47 [DNA] Found 0 donor strategies (>55% WR)
2026-12-25T05:16:47 [DNA] Generated 9 new mutations (4551 total active)
2026-12-25T05:16:54 hub-vintage-guard: OK local hub 2026-12-25T00:50:45.156795+00:00 >= origin/main 2026-12-25T00:50:45.156795+00:00
2026-12-25T05:16:56 8d8db7f1c..f3a186d47  HEAD -> main
2026-12-25T05:16:56 Pushed successfully on attempt 1
```
9 mutations generated from 3 weak candidates, 0 donors available, pushed on attempt 1. Note the 2026-12-24T22:10 push run 51675973671 failed - that is the repo-wide push storm window, not this workflow.

### 2. dna_strategy_pipeline - run 51843880566 (schedule, success, 2026-12-25 20:30:57Z) - GREEN_VERIFIED (with two warnings)
All 7 jobs success. Substantive lines:
```
2026-12-25T20:32:19 EvolveStrategies - INFO - Loaded 0 strategies for evolution
2026-12-25T20:32:19 EvolveStrategies - WARNING - Too few strategies, adding synthetic ones
2026-12-25T20:32:19 EvolveStrategies - INFO - Island evolution complete: 60 strategies across 4 islands
2026-12-25T20:33:37 Catalog registered: 128
2026-12-25T20:33:37 Permutations registered: 13485
2026-12-25T20:33:56 GeneratePicks - INFO - Generated 3 picks, written to genome/active_picks.json
2026-12-25T20:33:56 GeneratePicks - INFO - tier-filter: 13468 candidate id(s) not in factory_strategies (UNKNOWN -> emitted); factory registry holds 21286 strategy id(s)
2026-12-25T20:34:57 ProgressivePromotion - INFO - Evaluating 21286 strategies ...
2026-12-25T20:34:57 ProgressivePromotion - INFO - No tier changes.
```
The pipeline really does work (3 picks written, 128 catalog + 13485 permutations registered, 21286 evaluated). Two warnings worth recording: (a) the evolve job loads 0 strategies from the registry before falling back to synthetic ones - evolution is running on generated, not registered, population; (b) the notify job's Summary step ends with
```
2026-12-25T20:35:19 date: extra operand 'UTC'
```
`$(date -u +%Y-%m-%d_%H:%M:%S UTC)` is unquoted, so date exits 1 inside the `echo` argument and the step still succeeds - the run's summary Timestamp line is always empty. A one-line fix (`date -u +%Y-%m-%d_%H:%M:%S` + literal " UTC").

### 3. docroot-retire - run 51737824075 (push, failure, 2026-12-25 06:14:11Z) - RED (zero-job)
`gh run view --json jobs` returns `jobs: []` and `gh run view --log` returns "failed to get run log: log not found". The run is a zero-job push failure on branch `fix/lftp-ops-workflows-hosted` - it never started a job, so there is nothing to adjudicate. Same class as the discord-bot/discord-heartbeat/discord_status rows in batch 59. Only run listed for this workflow.

### 4. dxy-state-update - run 51795760824 (schedule, success, 2026-12-25 13:56:10Z) - GREEN_VERIFIED
```
2026-12-25T13:57:18 [dxy-state-updater] DXY=106.060 SMA20=105.421 5d=+0.01% → trend=NEUTRAL
2026-12-25T13:57:18 [dxy-state-updater] Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/dxy_state.json
2026-12-25T13:57:18 [main b8e34c5c] chore: dxy-state-update [skip ci]
2026-12-25T13:57:26 b66948036..64a7a5685  HEAD -> main
2026-12-25T13:57:26 Pushed successfully on attempt 1
2026-12-25T13:57:27 Artifact dxy-state-162 has been successfully uploaded! Final size is 375 bytes. Artifact ID is 17853075371
```
Real value fetched, state written, committed and pushed, artifact uploaded. Scheduled and current.

### 5. dynamic-alpha-engine - run 51843402968 (schedule, success, 2026-12-25 20:26:49Z) - GREEN with masked failures (NOT counted green)
The cycle does complete and does real work:
```
2026-12-25T21:05:58 Production scanner completed in 2250.5s (2250482ms)
2026-12-25T21:05:58 [WRITE] premium_signals.json  (0 signals: 0 HIGH / 0 MED / 0 WATCH)
2026-12-25T21:05:58 Track Record: 501 closed  |  WR=17.8%  |  P&L=$-40.98
2026-12-25T21:05:58 [AUDIT SYNC] Trade log: 327 rows inserted/updated
2026-12-25T21:06:19 Pushed successfully on attempt 1
```
but three live-path failures are hidden under the green badge:
```
2026-12-25T21:05:22 [4-TIER-CB] tier=4 action=HALT: System WR 12.0% < 35% (last 50 trades) — HALT
2026-12-25T21:05:22 [4-TIER-CB] T4 HALT: clearing all 0 active picks — manual review required to resume
2026-12-25T21:05:22 [VAR] Enforcement failed (safe fallback=1.0): '>=' not supported between instances of 'NoneType' and 'str'
2026-12-25T21:05:58 [KPI] Monitoring skipped (non-fatal): 'str' object has no attribute 'get'
2026-12-25T21:05:58 [AUDIT SYNC] MySQL credentials not found in env -- skipping MySQL sync
2026-12-25T21:05:58 [AUDIT SYNC] Complete: 0 snapshots, 327 trades, 4 ML metrics, 0 MySQL rows (PUSH FAILED - see the MySQL sync line above)
```
The circuit breaker is in permanent HALT (WR 12.0% over last 50 trades) and the run reports its own MySQL push as FAILED while exiting 0. This is a distinct root cause from issue #1917 (1045 rotating runner IPs): here the credentials are simply absent from the runner env. The VaR and KPI errors are type errors in live code paths. Candidate issue material; not filed this tick.

### 6. dynamic-universe - run 51841995576 (schedule, success, 2026-12-25 20:14:56Z) - GREEN_VERIFIED
```
2026-12-25T20:16:00 Dynamic Universe: 50 hot symbols
2026-12-25T20:16:00 Core symbols:     120
2026-12-25T20:16:00 Total universe:   170
2026-12-25T20:16:01 [main d23152a4] Dynamic universe update: 50 dynamic + 120 core = 170 total [skip ci]
2026-12-25T20:16:09 Push failed on attempt 1 (ref-lock race), extended backoff 10s...
2026-12-25T20:16:23 Pushed successfully on attempt 2
```
Universe rebuilt (170 symbols) and committed. Attempt 1 lost a ref-lock race and the retry loop recovered - the retry is working as designed, terminal line is success.

### 7. edge-decay-check - run 51745547822 (schedule, success, 2026-12-25 07:13:23Z) - GREEN_VERIFIED
```
2026-12-25T07:14:21 === Rolling edge monitor (HF tiers + UNTIERED) ===
2026-12-25T07:14:21 UNTIERED   {'status': 'OK', 'recent_wr': 0.537, 'baseline_wr': 0.205, 'decay_pp': -33.2, 'recent_n': 54, 'baseline_n': 995, 'as_of_utc': '2026-12-25T07:14:21.850361Z'}
2026-12-25T07:14:21 Wrote audit_trail/data/edge_decay_report.json
2026-12-25T07:14:23 Artifact edge-decay-report has been successfully uploaded! Final size is 340 bytes. Artifact ID is 17833151483
2026-12-25T07:14:38 [main af8104546] chore(edge-decay): refresh report [skip ci]
2026-12-25T07:14:40 Pushed successfully on attempt 1
```
Report computed, written, uploaded and committed. (decay_pp is negative = recent WR above baseline, status OK.)

### 8. edge-stability-daily - run 51701282754 (schedule, success, 2026-12-25 01:23:43Z) - GREEN_VERIFIED
```
2026-12-25T01:25:16 CRYPTO     verdict=RECENT_LIFT          n= 14161 PF= 0.59 WR=  2.5% Sharpe=-0.04  -> edge_stability_CRYPTO.json
2026-12-25T01:25:16 FOREX      verdict=NO_EDGE              n= 21775 PF= 0.10 WR=  0.1% Sharpe=-0.01  -> edge_stability_FOREX.json
2026-12-25T01:25:16 COMMODITY  verdict=NO_EDGE              n=  4567 PF= 0.44 WR=  0.4% Sharpe=-0.03  -> edge_stability_COMMODITY.json
2026-12-25T01:25:16 FUTURES    verdict=INSUFFICIENT_DATA    n=    84 PF= 0.56 WR=  2.4% Sharpe=-0.06  -> edge_stability_FUTURES.json
2026-12-25T01:25:23 b4031caa..ad405ff3  HEAD -> main
2026-12-25T01:25:23 Pushed successfully on attempt 1
```
Per-class verdicts computed over tens of thousands of trades and written, pushed. The numbers themselves are grim (WR under 3% everywhere except BTC-scale classes) but the workflow works.

## Tally and cursor
- GREEN_VERIFIED: 6 (dna-mutation-cycle, dna_strategy_pipeline, dxy-state-update, dynamic-universe, edge-decay-check, edge-stability-daily)
- GREEN with masked failures (not counted green): 1 (dynamic-alpha-engine)
- RED: 1 (docroot-retire, zero-job, no log)
- Cursor: next tick resumes at `ema-retracement-scan`.
