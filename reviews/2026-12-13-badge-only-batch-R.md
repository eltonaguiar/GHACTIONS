# badge-only batch R — 2026-12-13T16:45Z re-verification

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: the next 8 active *scheduled* workflows alphabetically by file slug after `incubator-strategies` (batch Q's cursor). `literal-secret-ratchet` was skipped — its triggers are `push`/`workflow_dispatch` only (already reviewed separately in `2026-12-13-literal-secret-ratchet-48939955933.md`). Every run id below was resolved from that workflow's own `/actions/workflows/{file}.yml/runs?branch=main&event=schedule` endpoint (none borrowed), and every cited line was re-tested as a literal substring of the run's own log zip after ANSI stripping.

Workflow definitions read from main at `6c78ccbdaa256de997c4ca6daf1b77f82c1c642f` (`git show FETCH_HEAD:<path>` in the prcheck clone).

| slug | run | attempt | created | verdict | cited line |
|---|---|---|---|---|---|
| incubator-strategies | 49133229562 | 1 | 2026-12-13T16:18:57Z | GREEN_VERIFIED | `2026-12-13T16:19:47.3493278Z Generated 2 pick(s)` |
| index-creator-content | 49063793904 | 1 | 2026-12-13T03:53:12Z | GREEN_VERIFIED (caveat) | `2026-12-13T03:53:39.1610486Z ✓ batch1: HTTP 200 on attempt 1 (4701 bytes)` |
| insider-trades-refresh | 47817207793 | 1 | 2026-12-07T12:09:48Z | GREEN_VERIFIED | `2026-12-07T12:15:37.6614751Z 2026-12-07 12:15:37 [refresh_insider_trades] INFO: Done \| tickers ok=119 fail=34 \| rows upserted=1619 \| open-market BUYS (P)=20` |
| kalshi-snapshot | 49110176454 | 1 | 2026-12-13T12:34:53Z | GREEN_VERIFIED | `2026-12-13T12:35:36.8662915Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/data/kalshi_snapshots/20261213T123536Z.json  markets=431  sport=all` |
| kimi-feb172026-live | 49122488307 | 1 | 2026-12-13T14:36:43Z | GREEN_VERIFIED (caveat) | `2026-12-13T14:38:17.3235112Z Signals generated: 0` |
| kimi-goldmine-collector | 49133055009 | 1 | 2026-12-13T16:17:16Z | GREEN_VERIFIED (caveat) | `2026-12-13T16:19:19.4379374Z Processed 20 picks` |
| live-monitor-refresh | 49129749157 | 1 | 2026-12-13T15:46:07Z | GREEN_VERIFIED (caveat) | `2026-12-13T15:46:15.0194413Z Total:  39 updated` |
| live_spike_trading | 49133046294 | 1 | 2026-12-13T16:17:12Z | SILENT_FAILURE | `2026-12-13T16:31:44.7346626Z ##[warning]artifact spike_trading_results.json missing - nothing to stage` |

**Result: 6 GREEN_VERIFIED (3 with caveats), 1 GREEN_VERIFIED (caveat, accounting defect), 1 SILENT_FAILURE.**

## Finding — live_spike_trading: the promised results artifact has never existed, and the badge stays green

Run 49133046294 (run_number 2444, 16:17:12 → 16:31:59, `conclusion=success`) is green while its own commit step emits `##[warning]artifact spike_trading_results.json missing - nothing to stage`. That is not a one-off: `GET /repos/.../commits?path=spike_trading_results.json` returns **0 commits** — the file has never been committed in the life of the workflow's history.

Mechanism (verified in source at `6c78ccbd`):

1. `live_spike_trader.py` writes its state only in `shutdown()` → `save_results("spike_trading_results.json")`, and `shutdown()` only runs from `main()`'s `finally:` block. The workflow runs `timeout 840 python -u live_spike_trader.py`, and the run log confirms `live_spike_trader stopped (rc=124; 124 = expected timeout cap)` — SIGTERM at the 14-minute cap terminates CPython without running `finally:`, so `save_results()` never executes.
2. The `Export spike picks to audit-readable JSON` step then sees `os.path.exists('spike_trading_results.json') == False`, emits `Exported 0 spike trader picks to data/spike_trader_active.json`, and the commit step stages a fresh `updated_at` over `"picks": []`. All 100 most recent commits touching `data/spike_trader_active.json` (2026-12-05T04:57Z → 2026-12-13T16:31Z, i.e. every 2-hourly run) carry `"picks": []`.
3. Even if the file were written, `AutonomousSpikeTrader.initialize()` (source at `6c78ccbd`) never loads prior state, and the in-memory close path requires a 30-minute max hold inside a 14-minute process — so `Total Trades: 0` in `print_status()` is structurally permanent, not a market observation.

So the workflow does real data work (`Data: 55 ok / 0 failed fetches`, `Active Signals: 0` every scan) but its only published artifact is a permanently empty dashboard file refreshed twice an hour, and its only failure signal is a `##[warning]` that does not affect the badge.

Fix shape: (a) handle SIGTERM (`signal.signal(SIGTERM, ...)` setting `running = False`) or write state inside the loop each scan instead of at shutdown; (b) persist and reload `spike_trading_results.json` in `initialize()` so active signals and `total_trades` survive across runs; (c) in the export step, treat a missing results file as `::error` (or `continue-on-error: false`) rather than a warning, so a run that produces nothing cannot be green.

## Caveats recorded, not adjudicated

- **index-creator-content** does real end-to-end work (5 offset batches, HTTP 200 each, `0 errors`, `total_creators_in_db: 115`), but its own summary line under-reports: batch 2's response body contains `"content_added": 1` while the last run line reads `Total new content added: 0`, and the per-batch summary prints `Batch 1: 15 creators processed, 0` with empty ensured/errors fields. The summary step greps the response files for `"content_added":`, `"creators_ensured_in_table":` and `"errors":` and sums them; the printed total disagrees with the batch payloads, so the run's content-added telemetry is not trustworthy. Work step itself is fine.
- **kimi-feb172026-live** is a three-cron workflow (scan :32/2h, validate :47/4h, optimize 00:12) routed through `_schedule-fields`; this run was a scan and printed `Signals generated: 0` with `Pushed successfully on attempt 1`. Sampled older scan runs: run 3782 (2026-12-08) reported `Signals generated: 1`, runs 3814 (12-10) and 3855 (12-12) reported 0 — so zero is a live market outcome on this scanner, not a masked failure. Separately, `KIMI_FEB172026/data/latest_signals.json` is absent from main (404 at HEAD; its last committed version is dated 2026-05-22), so the file the scanner logs as "Saved 0 signals to …" is never committed — a persistability gap worth a follow-up, not a batch-R verdict change.
- **kimi-goldmine-collector** ran real collection (20 picks processed, `By type: {"stock":19,"sports":1}`, pushed `1467ffed27a` on attempt 1) but emits `##[warning]stock_picks.json is a bare LIST (19 rows); consumers expect an object with "consensus_picks"`, its closed-trade tracker reports `Current picks: 0` / `First run — no previous snapshot to compare` despite `Performance: 270 closed, 21.9% WR`, and the tracked snapshot directory appears to be reset each run. Data-shape questions, not a masked failure of the step.
- **live-monitor-refresh** passed its fetch canary (`Total:  39 updated`, `Crypto: 29/14`, `Forex: 10/10`, `Stocks: 0/12 (market_open=False)`) and gated all 7 masked steps on success (`# all 7 masked steps succeeded`). Persistent per-symbol errors remain: `Error: EOSUSD: all sources failed`, `FTMUSD`, `MKRUSD` on every run — 3 of 14 crypto symbols are dead sources. Portfolio is real (`Portfolio Value: $7,950.16`, `Total Trades: 388 (W:81 L:307 WR:20.88%)`, `Cumulative PnL: $-1,057.58`).
- **insider-trades-refresh** is weekly (`59 11 * * 1`); the newest run is 2026-12-07 (run 31) because the next Monday slot is 2026-12-14. It upserted 1,619 rows across 119 tickers (34 failures are ETF symbols with no CIK — logged individually as `WARNING: X: no CIK`).
- **kalshi-snapshot** pushed only on attempt 3 after two ref-lock/fetch-first races (`Push rejected with a ref-lock/non-fast-forward race on attempt 1`, then `Push failed on attempt 2`); the retry path worked and the snapshot landed (`582580a56` → merged to `49c0973db` on main). Race load, not a defect in this workflow.
- **incubator-strategies** generated 2 picks and pushed `cbdf609fd`; it is the sibling of batch Q's `incubator-pipeline` caveat but here the scan is on live symbols (`LTCUSDT`, `ATOMUSDT`), not the degenerate seed-extraction path.

## Verification

8/8 run ids resolved from each workflow's own schedule endpoint; 8/8 log zips opened as `PK`; 8/8 `conclusion` values read as `success` (live_spike_trading included — that is the defect); 0 `##[error]` lines and 0 `Traceback` lines across the eight logs; every cited line re-tested as a literal substring of its own log after ANSI stripping. `spike_trading_results.json` absence confirmed two ways: 0 commits on `GET /repos/.../commits?path=spike_trading_results.json` and the run's own `##[warning]artifact ... missing`. `data/spike_trader_active.json` emptiness confirmed by reading the blob at 4 commits spanning 2026-12-05 → 2026-12-13 (all `{"picks": []}`).

## Not covered by this batch

The remaining scheduled rows after `live_spike_trading` (next cursor: `live_tracker`); hc-parity (RED, batch P) and hierarchical-bayes (SILENT_FAILURE, batch P, issue #2216) left unremediated; the Auto-Shutdown HARD_STOP sources; the Polymarket 410 fetcher; the 12 open Dependabot alerts (1 critical).
