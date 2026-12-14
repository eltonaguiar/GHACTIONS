# badge-only batch T188 — 2026-12-14T19:30Z (2026-12-14 14:30 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146 rows in `data/workflows.json` this tick), starting at `pick-funnel-nightly` (cursor left by batch T187). Next cursor after this batch: `prediction-market-agents` (61 rows remain in the class).

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log. No `##[error]` and no `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **pick-funnel-nightly** | 49214819326 | 2026-12-14T04:48:06Z | **GREEN_VERIFIED** | `2026-12-14T04:49:32.7913834Z 28 uploaded, 0 failed, 0 skipped (local missing)` |
| **pick-monitor-30min** | 49357950635 | 2026-12-14T18:15:41Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T18:16:29.3139665Z   OVERALL: 14 priced | 0W 14L 0F | Avg P&L -2.11% | Quality 0.0%` |
| **picks-now-refresh** | 49362341686 | 2026-12-14T18:36:57Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T18:44:42.4069347Z picks_now.json fresh: OK` |
| **picks_dispatch** | 48196924975 | 2026-12-09T00:32:25Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-09T00:43:55.4571128Z   [master-picks] Sent 'no picks' status (204)` |
| **pod-emission-audit** | 49217937636 | 2026-12-14T05:14:49Z | **GREEN_VERIFIED_WITH_WARNINGS** | `2026-12-14T05:15:30.2721982Z pod emission audit: 13 strategies, 7 phantom, 0 class-mismatch` |
| **pod-h201-forward-clock** | 49172183597 | 2026-12-13T22:24:19Z | **GREEN_VERIFIED** | `2026-12-13T22:26:03.3193874Z pod status @ 2026-12-13T22:26:03Z   (2 pods, journal pod_journal.jsonl)` |
| **populate-alpha-macro-daily** | 49164575627 | 2026-12-13T21:13:05Z | **GREEN_VERIFIED** | `2026-12-13T21:14:03.9296818Z [populate_alpha_macro] upserted 310 rows into alpha_macro` |
| **pre-spike-scan** | 49310753540 | 2026-12-14T14:35:34Z | **GREEN_VERIFIED** | `2026-12-14T14:36:25.0302503Z Scan complete: 0 picks | 27 pre-filtered | 0 fetch-failed` |

## Findings and observations

**1 — `picks_dispatch` is disabled and its delivery is gone (not a failure; retirement candidate).** GitHub API reports workflow state `disabled_manually` for `picks_dispatch.yml`; the last run is 48196924975 (2026-12-09T00:32:25Z, 1,124 runs total) whose terminal output is `[master-picks] Sent 'no picks' status (204)`. The YAML on main (d3adbb229) still declares cron `4 */4 * * *` but blanks `DISCORD_MASTER_PICKS` / `DISCORD_FRESH_PICKS` / `DISCORD_WEBHOOK` with the comment `Discord delivery disabled 2026-12-10 (owner directive)` and gates the run step on `vars.DISCORD_ENABLED == 'true'`. Two dead layers (schedule disabled + delivery disabled): the row stays in the badge class with a green badge from 5 days ago. Recommend retiring the workflow file/schedule rather than leaving it in inventory.

**2 — `pre-spike-scan` masks crashes with `|| echo`.** The step is `python pre_spike_detector.py --force || echo "Pre-spike scan error (non-fatal)"`, so a genuine crash would still be green. In run 49310753540 there was no error (`27 tickers`, `0 picks`, `0 fetch-failed`), so the verdict is GREEN_VERIFIED, but the soft-fail wrapper is the same class as the silent-failure findings already filed. No issue opened this tick (no observed failure, only a masking risk).

**3 — `pod-emission-audit` warns 7 of 13 manifest strategies are phantom.** Run 49217937636 logs `pod emission audit: 13 strategies, 7 phantom, 0 class-mismatch` plus `##[warning]7 of 13 manifest strategies are phantom (0 rows in both tables)` for vwap_reversion, bollinger_mr, faber_taa, faber_taa_paper_pilot, FXMom, etf_verified_dual_momentum and btc_4h_rsi_macd. The warning is emitted by design and the test suite passes (11 passed in 0.23s); phantom pods are a data/emission signal in the #2302 family, not a workflow failure.

**4 — `pick-monitor-30min` priced slate is 0W/14L (Quality 0.0%).** Run 49357950635 reports `OVERALL: 14 priced | 0W 14L 0F | Avg P&L -2.11% | Quality 0.0%` with 30 unpriced and many picks tagged `market closed` at 18:16Z. The workflow itself works (27 active picks loaded, 44 total, report written, commit 769938d8 pushed attempt 1); the zero win rate is a strategy-outcome observation, not a run defect.

**5 — `picks-now-refresh` has warnings but a clean terminal.** Screener scored 329 symbols (`n_scored=325`, 28 picks, `picks_now.json fresh: OK`); first push failed and attempt 2 succeeded (terminal `Pushed successfully on attempt 2`); FTP deploy complete. Warnings: DB save skipped (`nan can not be used with MySQL`), model picks 88.7h stale, OHLCV refresh 381 success / 288 failed, Binance 451 geo-block on all mirrors, `0/9 classes money-ready`.

## Per-row notes

- **pick-funnel-nightly** (49214819326, schedule): GREEN_VERIFIED — Cron `36 4 * * *`, 220 runs total. Fetched 58,596 picks (90d), 566 (24h), 4,542 outcomes; wrote pick_funnel_today.json, pick_funnel_90d.json, pick_funnel_rejected_universe.json, top_edges_per_class.json, nav_surface_edge_matrix.json (BLOCKED_SOURCE_SYSTEMS dropped 1,998 of 3,500 picks across 27 banned sources), strategy_ic_analysis.json (107 strategies) and commit cff7ed5c; FTP deploy uploaded 28 files to /audit and /audit2 and verified HTTP 206 on all 28.
- **pick-monitor-30min** (49357950635, schedule): GREEN_VERIFIED_WITH_WARNINGS — Cron `1 */2 * * *` (every 2h despite the 30min name), 2,437 runs. Loaded 27 active picks, 44 picks total across 3 sources: 14 priced (0W 14L 0F, Avg P&L -2.11%, Quality 0.0%), 30 unpriced (forex/equity/market closed), 0 outliers excluded. Wrote alpha_engine/data/pick_monitor_report.json, commit 769938d8, pushed attempt 1. Warning: every priced pick is a loss (0W/14L) and many quote 'market closed' at 18:16Z — strategy/outcome quality observation, not a workflow failure.
- **picks-now-refresh** (49362341686, schedule): GREEN_VERIFIED_WITH_WARNINGS — Cron `27 6,12,18 * * *`, 573 runs. Screener scored 329 symbols -> picks_now.json n_scored=325, 28 picks, generated_at 18:38:36Z, freshness guard 'fresh: OK'; merge_model_picks added 3; DB save 'Saved 3 picks'; 17 resolutions applied. First push failed (attempt 1 'failed to push some refs'), attempt 2 succeeded — terminal line is the success. Warnings: `[WARN] DB save skipped (use GHA for production tracking): nan can not be used with MySQL`; model picks warning 88.7h old (>48h); OHLCV refresh 381 success / 288 failed; Binance 451 geo-block on all mirrors (crypto priced via fallback); 0/9 classes money-ready. FTP deployed 4 files (picks_now.json 151,556 B) with stale=False.
- **picks_dispatch** (48196924975, schedule): GREEN_VERIFIED_WITH_WARNINGS — Workflow state is disabled_manually (GitHub API) — YAML still declares cron `4 */4 * * *` but no scheduled run has executed since 48196924975 (2026-12-09T00:32:25Z; 1,124 runs total). Last log line: sent 'no picks' status (204) to #master-picks. YAML (on main d3adbb229) also blanks DISCORD_MASTER_PICKS / DISCORD_FRESH_PICKS / DISCORD_WEBHOOK with 'Discord delivery disabled 2026-12-10 (owner directive)' and gates the run step on vars.DISCORD_ENABLED=='true'. Not a failure; retirement candidate — drop the schedule/YAML rather than leaving a disabled job in the inventory.
- **pod-emission-audit** (49217937636, schedule): GREEN_VERIFIED_WITH_WARNINGS — Cron `1 5 * * *`, 43 runs. Audited 13 manifest strategies: 7 phantom (POD-CRYPTO-VWAP-REVERSION vwap_reversion, POD-CRYPTO-BOLLINGER-MR bollinger_mr, POD-FABER-TAA faber_taa + faber_taa_paper_pilot, POD-FOREX-USDJPY-MOMENTUM FXMom, POD-ETF-DUAL-MOMENTUM etf_verified_dual_momentum, POD-CRYPTO-BTC4H-RSIMACD btc_4h_rsi_macd), 0 class-mismatch; emits ::warning by design; tests 11 passed in 0.23s. Phantom pods are an emission/data signal (same family as #2302), not a run failure.
- **pod-h201-forward-clock** (49172183597, schedule): GREEN_VERIFIED — Cron `20 22 * * *`, 26 runs. Recorded the daily H-201 forward rows (1 insertion), commit 25b1f9d3, rebased then pushed attempt 1. 2 pods gated: POD-EQUITY-H201-XSMOM-6M pre_registered 29 days / 6 trades (6/10), POD-EQUITY-BREAKOUT-LIMIT observe 0/50. Post-job 'Failed to save: Unable to reserve cache ... another job may be creating this cache' is non-fatal setup-python cache noise. Next run 2026-12-14T22:20Z not yet due at review time.
- **populate-alpha-macro-daily** (49164575627, schedule): GREEN_VERIFIED — Cron `7 21 * * *`, 196 runs. yfinance pull: ^VIX 313 rows, SPY / ^TNX / ^FVX / DX-Y.NYB 310 rows each (2025-09-19 -> 2026-12-11), 310 common trading dates, upserted 310 rows into MySQL alpha_macro, ~10s after pip install. No dry_run.
- **pre-spike-scan** (49310753540, schedule): GREEN_VERIFIED — Cron `26 12,13,14 * * 1-5` (weekdays), 406 runs. 27 tickers, stage=EARLY, min_score=60, 0 picks, 0 fetch-failed; wrote pre_spike_picks.json, commit 86cf0eca (1 insertion), pushed attempt 1. Footgun noted: step command is `python pre_spike_detector.py --force || echo "Pre-spike scan error (non-fatal)"`, so a real crash would still exit 0/green; no error in this run.

## Also this tick — PR #2314 re-review (fix for #2312)

Re-checked PR #2314 (`fe79c1d8`, +6/-1 `alpha_engine/run_massive_mutations.py`) after the two pending test shards completed: all 16 checks SUCCESS except one SKIPPED (`Gitleaks tree + recent commits scan`); `mergeable=MERGEABLE`, `mergeStateStatus=CLEAN`. Independently verified on main `d3adbb229`: L999-1002 gates only `btc_100`; `CANDLE_COUNTS=[100,500,2000]`; `fetch_candles` returns `[]` on all-source failure so `ready_2000==0` on the 48922187597 log shape; `__main__` L1236-1243 exits 1 on None; `overnight-mutations.yml` L50 runs the script unguarded so the commit step is skipped and the run goes red; `git grep` confirms `__main__` is the only caller. Comment 7711296871: **APPROVE / merge-ready**, hold from TICK 196b cleared; not merged here (other-seat PR).

## Not done

- No code PRs opened this tick; #2313 (parquet-ingest) still has only the issue, no PR.
- Did not merge PR #2314 (other seat) or touch #2284 / #2278.
- `data/*.json` (generator-owned) and the sheet untouched; no new issues filed.
- Rows `pick-funnel-nightly`..`pre-spike-scan` verdicts are recorded as review files only; the generator-owned `data/workflows.json` rows are not edited here.

