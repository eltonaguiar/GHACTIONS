# Badge-only backlog batch (8 rows) - 2026-12-16 tick T251

Each row was a scheduled row carrying a green run badge. Verdicts below cite a run id and
verbatim timestamped runtime lines from that workflow's OWN runs endpoint (findtorontoevents_antigravity.ca).

## VERIFIED (run did its job, real runtime evidence)

### daily-miracle-scan - run 49927552091 - GREEN_VERIFIED
- `2026-12-16T23:04:20.6015616Z === Miracle DayTrades Daily Scan ===`
- `2026-12-16T23:04:32.6555686Z {"ok":true,"elapsed":"11.67s","steps":["Schema: OK","Resolve: W:0 L:0 E:1 pending:1","Learning: 8 strategy adjustments made",`
- `2026-12-16T23:04:32.6702881Z   Scanner: scanned=66 signals=0 saved=0 time=10.31s`
- `2026-12-16T23:04:32.6704345Z   Dashboard: total=251 today=0 win_rate=5.62% PF=0.1826`
- `2026-12-16T23:04:32.9352058Z miracle.html: HTTP 200 (curl rc=0)` / `miracle.html: live (HTTP 200)`
- Real scan + dashboard + live page check. VERIFIED.

### torontoevent-goldmine-tracker - run 49944935434 - GREEN_VERIFIED
- `2026-12-17T00:49:34.4265546Z Archive response: {"ok":true,"action":"archive","stats":{"consolidated":{"inserted":0},"live_signal":{"inserted":0,"upd`
- `2026-12-17T00:49:34.6511229Z Maintenance response: {"status":{"stale_sports_picks":0,"stale_meme_picks":0,"stale_penny_picks":0,"consolidated_missin`
- `2026-12-17T00:49:34.8422665Z Status: {"status":{"stale_sports_picks":0,`
- `2026-12-17T00:49:35.0716008Z Active alerts: 10`
- `2026-12-17T00:49:35.0716930Z  Goldmine tracker maintenance complete on torontoevent.net`
- Archive + maintenance + status all return ok. VERIFIED.

### daily-picks-snapshot - run 49917523236 - GREEN_VERIFIED
- `2026-12-16T22:10:28.9605203Z Snapshot time: 2026-12-16 17:10:28`
- `2026-12-16T22:10:28.9607154Z Crypto picks: 19` / `Stock picks:  6` / `Total:        25`
- `2026-12-16T22:10:29.4160803Z 5 high-conviction signals (strength 70+)` (ARBUSD CRYPTO strength=100, NFLX STOCK strength=73)
- `2026-12-16T22:10:29.6365211Z 0 winning trades (7d)`
- Snapshot + momentum + wins all executed with real numbers. VERIFIED.

### crypto-winner-scan - run 49941533766 - GREEN_VERIFIED
- `2026-12-17T00:28:01.4539201Z Pairs scanned: 108`
- `2026-12-17T00:28:01.4540244Z Winners found: 0`
- `2026-12-17T00:28:01.7048382Z Resolved: 0 signals` / `Wins: 0 | Losses: 0 | Win Rate: 0%`
- `2026-12-17T00:28:01.9416520Z Total signals: 612` / `Win rate: 40.2%` / `Resolved: 612 | Pending: 0`
- Real scan + stats leaderboard. VERIFIED (0 winners this run but scan & stats function).

### goldmine-tracker - run 49944245781 - GREEN_VERIFIED
- `2026-12-17T00:45:08.3802054Z Archive response: {"ok":true,"action":"archive","stats":{"consolidated":{"inserted":0},"live_signal":{"inserted":55,"up`
- `2026-12-17T00:45:09.2360490Z Health check response: {"ok":true,"action":"check_health","result":{"health_snapshots":8,"alerts_created":11}}`
- `2026-12-17T00:45:09.7456019Z Maintenance response: {"status":{"stale_sports_picks":0,`
- `2026-12-17T00:45:10.3685332Z Goldmine tracker archive + health both ok`
- Archive (55 inserted) + health + maintenance all ok. VERIFIED.

## PROVISIONAL_GREEN (ran success; log evidence thin)

### stale-branch-cleanup - run 49231704007 - PROVISIONAL_GREEN
- Signal lines are only runner setup + API compares: `GET /repos/eltonaguiar/findtorontoevents_antigravity.ca/compare/main...backup%2Frepo-clean-unbacked-2026-11-24 - 404` and `compare/main...gh-pages - 404`.
- No deletion-count / cleanup result line is echoed; the github-script API calls return 404 (branches already absent). No visible side-effect line to verify actual cleanup. Conclusion=success but evidence thin -> PROVISIONAL_GREEN.

## PROBLEM (green badge but masked failure / real defect)

### refresh-creator-updates - run 49961312162 - BADGE_GREEN_BUT_PROBLEM
- `2026-12-17T02:59:10.9649356Z curl_rc=0 http_code=500 content_type=text/html; charset=utf-8`
- `2026-12-17T02:59:10.9672805Z <?xml version="1.0" encoding="UTF-8"?>` (Apache error page, `<title>Server error!</title>`)
- `2026-12-17T02:59:11.0183366Z 50webs shared host returned a server-side error; marking non-fatal.`
- The endpoint returned HTTP 500 but the workflow exits 0 ("non-fatal") -> green badge while the creator refresh actually failed. Masked failure.

### sec-edgar-fetch - run 49804935422 - RED (schedule run FAILS)
- Conclusion=failure (verified via `gh run view 49804935422` -> conclusion=failure, event=schedule).
- The handler DOES work: `{"ok":true,"action":"fetch_form4","stats":{"tickers_processed":5,"filings_found":46,...,"trades_inserted":0,"trades_skipped":167,...` (batch 0), `filings_found":40` (batch1), `filings_found":26` (batch2).
- BUT the workflow's jq guard reads a top-level `.tickers_processed` (returns 0) because the field is nested under `.stats`: `N=$(printf '%s' "$RESP" | jq -r 'if .ok then (.tickers_processed // 0) else 0 end'` -> `tickers_processed=0` each batch, `Total tickers processed across batches: 0` -> `exit 1`.
- Root cause: guard jq path is wrong (must be `.stats.tickers_processed`), so every schedule run fails even though the endpoint processes 5 tickers/batch. RED defect.
