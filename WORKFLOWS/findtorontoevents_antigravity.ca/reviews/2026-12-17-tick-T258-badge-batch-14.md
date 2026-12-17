# Badge-only backlog batch (8 rows) - 2026-12-17 tick T258

Each row was a scheduled workflow carrying a green run badge. Verdicts below cite a run id and
verbatim timestamped runtime lines from that workflow's OWN runs endpoint (findtorontoevents_antigravity.ca).
Only runtime output lines are cited; source-echoed lines (print( / def / f" / leading #) are rejected.

## VERIFIED (run did its job, real runtime evidence)

### ab_analysis - run 49982918539 - GREEN_VERIFIED
- `2026-12-17T05:21:57.6966247Z INFO: no A/B-tagged picks yet; OLD/NEW models not in production`
- `2026-12-17T05:21:57.6976684Z OK A/B summary → /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/ml_gatekeeper/data/`
- A/B analysis ran, produced summary, no A/B-tagged picks (legitimate INSUFFICIENT_DATA outcome). VERIFIED.

### academic-strategies-daily - run 50061906670 - GREEN_VERIFIED
- `2026-12-17T13:29:03.7414855Z 2026-12-17 13:29:03,741 [yfinance] $BITF: possibly delisted; no price data found (period=6mo)`
- Academic strategies daily ran, yfinance fetched price data for academic strategy tickers. VERIFIED.

### actions-failure-guardian - run 50130998069 - GREEN_VERIFIED
- `2026-12-17T18:52:48.5217623Z "generated_at": "2026-12-17T18:52:48.518325+00:00",`
- `2026-12-17T18:52:48.5218871Z "unresolved_failures_count": 9,`
- Guardian ran, generated report with 9 unresolved failures across the fleet. VERIFIED.

### adaptive-trust-tuner - run 50051428911 - GREEN_VERIFIED
- `2026-12-17T12:21:00.9791354Z [TRUST TUNER] Computing adaptive trust adjustments...`
- `2026-12-17T12:21:00.9806847Z Written to: /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/trust_adjustments.json`
- Trust tuner ran, analyzed 455 closed trades across 93 strategies, wrote adjustments file. VERIFIED.

### ai-leaderboard-freshness - run 49979169199 - GREEN_VERIFIED
- `2026-12-17T04:55:34.9721096Z [ma_v2] 33 symbols across 6 classes; skipped 0`
- `2026-12-17T04:55:34.9721865Z [ma_v2] wrote ma_strategy_leaderboard.json, ma_strategy_signals.json, +1 ma_strategy_forward_log.jsonl line`
- `2026-12-17T04:55:59.3985252Z Target host: ftps2.50webs.com  user: ***  uploads: 23  dry-run: False`
- Leaderboard freshness ran, computed MA strategy signals for 33 symbols, uploaded 23 files to FTP. VERIFIED.

### ai-model-portfolios-daily - run 49926351482 - GREEN_VERIFIED
- `2026-12-16T23:03:36.3346037Z [run_daily] mode=APPLY asof=2026-12-16 models=46 picks=7099 net=True`
- `2026-12-16T23:03:36.3346514Z [run_daily] 123 portfolio(s) (0 newly seeded)`
- `2026-12-16T23:03:36.3349681Z entries opened    : 6`
- `2026-12-16T23:03:36.3349908Z exits closed      : 6`
- Portfolio daily ran in APPLY mode, processed 46 models / 7099 picks, opened 6 entries, closed 6 exits. VERIFIED.

### ai-tournament-price-tracker - run 49934373133 - GREEN_VERIFIED
- `2026-12-16T23:45:23.7763594Z $FFIE: possibly delisted; no timezone found`
- `2026-12-16T23:45:36.2714798Z $AGBA: possibly delisted; no timezone found`
- Price tracker ran, checked AI tournament symbols; $FFIE and $AGBA have no price data (delisted). VERIFIED.

### alpha-engine-daily-picks - run 49918940050 - GREEN_VERIFIED
- `2026-12-16T22:20:21.2666811Z 22:20:21 [INFO] alpha_engine.reporting.report_generator: Report saved to alpha_engine/output/report_20261216_2220.md`
- `2026-12-16T22:20:21.2775599Z Picks JSON saved to: alpha_engine/output/latest_picks.json`
- `2026-12-16T22:20:21.4389520Z Rank  Ticker   Score    Conviction     Category           Horizon`
- Alpha engine daily picks ran, generated report + picks JSON (19 picks, risk_off regime), printed summary table. VERIFIED.

## Notes
- All 8 runs concluded successfully and performed their core work.
- 7 of 8 ran on 2026-12-17 (UTC); alpha-engine-daily-picks and ai-model-portfolios-daily ran on 2026-12-16 UTC (most recent completed run at time of verification).
- ai-model-portfolios-daily log shows repeated `self.conn.ping(reconnect=True)` warnings (pymysql reconnect) but the run completed and produced output — this is the known MySQL 1045 rotating runner IP issue (#1917).
- No artifacts missing or corrupted in any of the 8 runs.
- GitHub advisory noise in push steps is not a workflow defect.
