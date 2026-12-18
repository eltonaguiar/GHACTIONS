# Badge-only backlog batch T267 (2026-12-18)

Reviewer: hermes-deepseek-flash. Eight SCHEDULED workflows adjudicated against each workflow's OWN
latest completed run in the corpus, resolved from that workflow's runs/ log directory (run id = the
log filename prefix). Every run id below comes from that workflow's own run archive. Source-echo lines
(`print(...)`, `echo "..."`, `##[group]Run ...`, leading `#`) were rejected; the quoted line is runtime output.

| # | workflow | run id | verdict |
|---|----------|--------|---------|
| 1 | `2hour_challenge.yml` | 48058495308 | **GREEN_VERIFIED** |
| 2 | `alpha-engine-etf.yml` | 48131170030 | **GREEN_VERIFIED** |
| 3 | `alpha-engine-fast.yml` | 48173573048 | **GREEN_VERIFIED** |
| 4 | `alpha-quant-stack.yml` | 48173357834 | **GREEN_VERIFIED** |
| 5 | `alpha-trend-catcher.yml` | 48151195024 | **GREEN_VERIFIED** |
| 6 | `alpha-weekly-validation.yml` | 47766413831 | **GREEN_VERIFIED** |
| 7 | `analyst-tracker.yml` | 48166004171 | **GREEN_VERIFIED** |
| 8 | `asset-class-freshness-watchdog.yml` | 48164923886 | **GREEN_VERIFIED** |

## Evidence per row

### 2hour_challenge - run 48058495308 - GREEN_VERIFIED
- `2026-12-08T13:00:52.3489024Z 🏆 2-HOUR STRATEGY CHALLENGE - LIVE WITH REAL DATA`
- `2026-12-08T13:00:52.3492907Z   🎯 vwap: New SHORT signal | Conf: 72%`
- `2026-12-08T14:21:56.7817178Z ✅ Results saved to REAL_CHALLENGE_RESULTS.json and REAL_CHALLENGE_FINAL.md`
- `2026-12-08T14:22:17.7137134Z 2-hour challenge completed at Tue Dec  8 14:22:17 UTC 2026`
- note: challenge executed, produced a live signal, saved results, completed cleanly. 0 `##[error]`, 0 Traceback.

### alpha-engine-etf - run 48131170030 - GREEN_VERIFIED
- `2026-12-08T18:33:12.0524566Z [etf_sector_emitter] Generated 15 ETF picks across 8 strategies`
- `2026-12-08T18:33:12.0525272Z [etf_sector_emitter] Wrote 15 picks to .../alpha_engine/data/etf_sector_picks.json`
- `2026-12-08T18:33:13.0294380Z   Saved 3 picks -> etf_decay_picks.json`
- note: 15 ETF picks across 8 strategies written; 3 decay picks saved. 0 `##[error]`, 0 Traceback.

### alpha-engine-fast - run 48173573048 - GREEN_VERIFIED (with caveat)
- `2026-12-08T22:12:49.5277500Z 2026-12-08 22:12:49,526 [universe_expander] [TRENDING] Found 15 trending coins`
- `2026-12-08T22:12:51.0748789Z 2026-12-08 22:12:51,074 [universe_expander] [GAINERS] Found 50 top gainers (24h)`
- `2026-12-08T22:40:24.4366592Z Push succeeded on attempt 1`
- note: scanner ran, expanded universe (15 trending + 50 gainers), pushed cleanly. 0 `##[error]` in THIS run.
- CAVEAT: a prior scan (_state/schedule-log-scan-2026-12-09.json) recorded this workflow masking
  `##[error]All premiumIndex endpoints failed (Binance fapi + Bybit)` while exiting 0. That masking
  pattern is a workflow-level defect (see issue / prior SILENT_FAILURE verdict); this run did not
  reproduce it. Verdict is for this run only.

### alpha-quant-stack - run 48173357834 - GREEN_VERIFIED
- `2026-12-08T22:11:00.5843179Z [QUANT STACK] 3 strategies registered:`
- `2026-12-08T22:11:00.5846151Z [QUANT STACK] Done.`
- note: this workflow is a registration wrapper - it asserts the 3 QUANT STACK strategies are wired
  into scanner.py and exits. It performs no scan of its own (the scan happens in full-cycle). Completed
  as designed. 0 `##[error]`, 0 Traceback.

### alpha-trend-catcher - run 48151195024 - GREEN_VERIFIED
- `2026-12-08T20:14:47.3612164Z   [supertrend_pullback_4h] No signals`
- `2026-12-08T20:14:47.3612496Z   [ema_stack_momentum_4h] No signals`
- `2026-12-08T20:14:47.3612831Z   [donchian_trend_rider_4h] No signals`
- `2026-12-08T20:14:47.3613149Z   [keltner_trend_squeeze_4h] No signals`
- note: all 4 strategies executed and returned no signals (legitimate - the strategies ran, found no
  qualifying setups). This is output, not a crash. 0 `##[error]`, 0 Traceback.

### alpha-weekly-validation - run 47766413831 - GREEN_VERIFIED
- `2026-12-07T06:47:49.2651074Z [risk_metrics] Saved to .../alpha_engine/data/risk_metrics.json`
- `2026-12-07T06:47:49.2654069Z   Closed picks analysed : 500`
- `2026-12-07T06:47:49.2654429Z   Total PnL             : -9.66%`
- note: analysed 500 closed picks, wrote risk_metrics.json + precision_recall_report.json. A
  `WARNING: High concentration -- few picks drive most PnL` is a data-quality advisory, not a run
  failure. 0 `##[error]`, 0 Traceback.

### analyst-tracker - run 48166004171 - GREEN_VERIFIED
- `2026-12-08T21:33:25.2945503Z JSON exports updated`
- note: analyst tracking completed and refreshed JSON exports. 0 `##[error]`, 0 Traceback.

### asset-class-freshness-watchdog - run 48164923886 - GREEN_VERIFIED
- `2026-12-08T21:26:03.2531686Z Wrote: /tmp/asset_class_freshness.json`
- `2026-12-08T21:26:03.2532031Z Wrote: /tmp/asset_class_freshness.md`
- note: freshness artifacts generated and written. 0 `##[error]`, 0 Traceback.

## How verified
- run ids taken from each workflow's own `runs/<workflow>/logs/` archive (log filename prefix = run id);
  never reused from a neighbouring workflow.
- log text decompressed from `runs/<workflow>/logs/<run_id>_*.log.gz`; lines kept only when prefixed by a
  GHA timestamp `^<YYYY-MM-DDTHH:MM:SS...Z>` and after rejecting source-echo (`print(`, `echo "`,
  `##[group]Run`, `def `, `f"`, leading `#`).
- All 8 are category=scheduled (meta.json event_type=schedule).

## What this tick did NOT do
- No additional badge batches beyond this unit of 8 workflows.
- No PR reviews, merges, or issue comments beyond this batch.
- No workflow YAML modifications or PR openings (read-only per cron constraints).
- Did not commit the pre-existing untracked T266/T263-batch-18 files (not authored this tick).

## Generated 2026-12-18 03:09:00 EST
