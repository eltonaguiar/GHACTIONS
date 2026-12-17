# Badge-only backlog batch (8 rows) - 2026-12-17 tick T253

Each row was a scheduled workflow carrying a green run badge. Verdicts below cite a run id and
verbatim timestamped runtime lines from that workflow's OWN runs endpoint (findtorontoevents_antigravity.ca).
Only runtime output lines are cited; source-echoed script lines (ANSI `\x1b[36;1m`-prefixed) are rejected.

## VERIFIED (run did its job, real runtime evidence)

### deploy-health-watchdog - run 49982084633 - GREEN_VERIFIED
- `2026-12-17T05:14:52.0507230Z PASS net_pair_fingerprint         ok:true`
- `2026-12-17T05:14:52.0507860Z PASS net_goldmine_maintenance     ok:true`
- `2026-12-17T05:14:52.0508331Z PASS ca_pair_fingerprint          ok:true`
- `2026-12-17T05:14:52.0508866Z PASS ca_spike_scanner             ok:true`
- Watchdog probed all four monitored endpoints and reported live ok. VERIFIED.

### copy-trader-intelligence - run 49979652254 - GREEN_VERIFIED
- `2026-12-17T04:57:29.0427183Z 11 traders tracked` / `COPY TRADER LEADERBOARD -- Sorted by Profit Factor`
- `2026-12-17T04:57:29.0438136Z Performance tracking complete.`
- `2026-12-17T04:58:15.7532883Z OKX scan complete: 9 traders, 12 picks`
- `2026-12-17T04:58:15.7533663Z Saved 9 trader profiles to .../copy_trader_intel/data/okx_trader_profiles.json`
- `2026-12-17T04:58:15.7534732Z Saved 12 picks to .../copy_trader_intel/data/okx_picks.json`
- Tracker + leaderboard + OKX scanner all ran and wrote artifacts. VERIFIED.

### recommended-portfolio - run 49977832627 - GREEN_VERIFIED
- `2026-12-17T04:43:49.3647097Z RECOMMENDED PORTFOLIO GENERATOR`
- `2026-12-17T04:43:49.3651688Z Saved to .../alpha_engine/data/recommended_portfolio.json`
- `2026-12-17T04:43:49.5285978Z [main 2d20d054] Recommended portfolio 2026-12-17 04:43 UTC [skip ci]`
- `2026-12-17T04:43:54.1951845Z Pushed successfully on attempt 1`
- Generator wrote recommened portfolio and pushed it. VERIFIED.

### sustained-gainer-scan - run 49979783604 - GREEN_VERIFIED
- `2026-12-17T04:58:52.8031655Z alpha_engine.sustained_gainer: Scan universe: 58 symbols with >$5M volume`
- `2026-12-17T04:59:00.1701945Z Scan complete: 6 scanned, 0 signals, 4 blocked (>15%), 0 open positions`
- `2026-12-17T04:59:00.1708289Z Scan complete at 2026-12-17T04:59:00.170248+00:00`
- `2026-12-17T04:59:03.6465166Z Pushed successfully on attempt 1`
- Scanner enumerated the universe, ran the confluence gate, and pushed its results. 0 signals this run is a legit outcome (4 blocked). VERIFIED.

### alpha-verify-predictions - run 49974218484 - GREEN_VERIFIED
- `2026-12-17T04:16:05.8396321Z [VERIFY] Checked 3, updated 3, skipped 0`
- `2026-12-17T04:16:05.8396844Z [VERIFY] Summary: 1 correct, 1 wrong, 3 neutral, 0 pending`
- `2026-12-17T04:16:05.8397253Z [VERIFY] Accuracy: 50.0%`
- `2026-12-17T04:16:05.8397947Z [VERIFY] Written to .../alpha_engine/data/prediction_verification_log.json`
- `2026-12-17T04:16:46.1768805Z Successfully rebased and updated refs/heads/main.`
- Prediction verification updated predictions, computed accuracy, and wrote the log. VERIFIED.

### ai-model-portfolios-daily - run 49926351482 - GREEN_VERIFIED
- `2026-12-16T22:58:33.0080537Z [init_db] loaded 5 statement(s) from .../tools/portfolios/schema.sql`
- `2026-12-16T23:04:27.7456124Z [export_json] wrote .../audit_dashboard/data/pf_portfolios.json`
- Series of `uploaded /findtorontoevents.ca/audit/data/pf_portfolio_<model>__<risk>.json` uploads (aimlapi_gpt4o, cerebras_llama4, claude_haiku_4_5, claude_opus, command_a ...)
- `2026-12-16T23:04:54.4229515Z Pushed successfully on attempt 1`
- Daily portfolio builder initialized schema, generated portfolios per model/risk tier, exported + uploaded them. VERIFIED.

### clean-ledger-v2-rebuild - run 49940015072 - GREEN_VERIFIED
- `2026-12-17T00:21:04.1058392Z build_clean_ledger_v2.py — EXECUTE MODE`
- `2026-12-17T00:21:04.1059696Z Populated trading_picks_v2: 132843 rows`
- `2026-12-17T00:21:04.1060487Z BACKFILL_CORRUPT: 3 rows` / `SPLIT_AFFECTED: 2 rows` / `STALE_RESOLVED: 12365 rows`
- `2026-12-17T00:21:04.1061744Z Inserted 65165 rows after basic exclusions`
- `2026-12-17T00:21:04.1063817Z Total rows: 132,843` / `CLEAN: 81,592 (61.4%)`
- Ledger rebuild ran in execute mode and produced real row counts. VERIFIED.

### genome-daily-pipeline - run 49965788063 - GREEN_VERIFIED
- `2026-12-17T03:15:09.3867717Z Starting download of artifact to: .../genome/data/market`
- `2026-12-17T03:14:41.1296546Z [OK] BTC/USDT 1h via binanceus: 300 candles` (+ ETH/SOL across timeframes)
- `2026-12-17T03:35:20.6921217Z 🎉 Sync complete. Saving current server state to "/tdotevent.ca/genome/.ftp-deploy-sync-state.json"`
- `2026-12-17T03:35:20.8122588Z Time spent deploying: 730 milliseconds (1.26 MB/second)`
- Genome pipeline fetched fresh market data and deployed the updated genome site via FTP with a verified sync-complete state. VERIFIED.

## Notes / minor observations
- No hard failures, masked steps, or standby paths in this batch — all 8 workflows executed their core action and produced real output or side effects.
- familiar vulnerabilities notice appears in the push step of several workflows (GitHub advisory `11 vulnerabilities: 3 high, 7 moderate, 1 low`) — advisory noise, not a workflow defect.
- T251 defects (sec-edgar-fetch jq path, refresh-creator masked 500) remain open and were not re-reviewed here.
