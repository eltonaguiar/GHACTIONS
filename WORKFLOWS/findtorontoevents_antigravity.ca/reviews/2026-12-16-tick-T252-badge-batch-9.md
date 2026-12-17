# Badge-only backlog batch (8 rows) - 2026-12-16 tick T252

Each row was a scheduled workflow carrying a green run badge. Verdicts below cite a run id and
verbatim timestamped runtime lines from that workflow's OWN runs endpoint (findtorontoevents_antigravity.ca).
Only runtime output lines are cited; source-echoed script lines (ANSI `\x1b[36;1m`-prefixed) are rejected.

## VERIFIED (run did its job, real runtime evidence)

### deals-refresh - run 49312769956 - GREEN_VERIFIED
- `2026-12-14T14:45:17.3162292Z API OK  19 categories available`
- `2026-12-14T14:45:17.7079939Z === Canadian Deals Check ===`
- `2026-12-14T14:45:17.808| Active today: 6` / `Upcoming: 4` / `Samples by mail: 5` / `Deal sites: 10`
- `2026-12-14T14:45:17.9506816Z Deals page: HTTP 200 OK`
- `2026-12-14T14:45:18.082| Search "starbucks": 1 birthday freebie matches` / `Search is working correctly.`
- Deals API + expiry scan + page check + search all produced real output. VERIFIED.

### secret-rotation-check - run 49742270643 - GREEN_VERIFIED
- `2026-12-16T07:16:58.3804618Z - verdict: **all credentials inside their declared expiry**`
- `2026-12-16T07:16:58.380 | | GH_PAT | eltonaguiar | 2027-01-04 | 19 | **ok** |`
- Artifact produced: `secret-rotation-check.zip` uploaded, `SHA256 digest ... f70e7a6d...`, `Artifact ID 16973131631`.
- Check ran with real declared-expiry table and ok verdict. VERIFIED.

### gha-stale-workflows-audit - run 49724763998 - GREEN_VERIFIED
- `2026-12-16T05:17:23.9214315Z Total workflows on GitHub: 444`
- `2026-12-16T05:17:23.9215044Z Never run: 2`
- `2026-12-16T05:17:23.921` `Latest run >= 30.0 days ago: 7` with enumerations (db-secret-scan 193.9d ago, sports-* 30.2d, mermaid-test-deploy 31.5d, sports-forensics-weekly 36.9d).
- `2026-12-16T05:17:23.9686062Z check_workflow_sparse_safe_push: OK (no sparse+safe_push conflicts)`
- Audit enumerated real stale/disabled workflows. VERIFIED.

### cftc-cot-refresh - run 48975616449 - GREEN_VERIFIED
- `2026-12-16T12:44:10.7946184Z 2026-12-12 12:44:10 [INFO] Done | symbols ok=11 fail=0 | rows upserted=132`
- Per-symbol upserts logged: `CL -> 12 weekly rows upserted`, `CT -> 12`, ... `ZW -> 12` (11 symbols x 12).
- Refresh wrote 132 rows to DB, zero failures. VERIFIED.

### auto-retire-daily - run 49761380361 - GREEN_VERIFIED
- `2026-12-16T09:13:55.4079781Z AUTO_RETIRE_APPLY=0 (DRY-RUN)`
- `2026-12-16T09:13:55.4080340Z Strategies evaluated: 135`
- Quarantine list produced with reasons: `QUARANTINE aggregated_picks: PF 0.35 < 0.5 after 57 trades`, `QUARANTINE crypto_winners: PF 0.15 < 0.5 after 50 trades`, etc.
- Audit/classifier ran over 135 strategies in dry-run (apply=0 by config). VERIFIED.

### live-monitor-refresh - run 49970296674 - GREEN_VERIFIED
- `2026-12-17T03:46:55.1896587Z Algorithms analyzed: 0` and `Applied: [{'algorithm': 'Ichimoku Cloud', ... 'tp': 5, 'sl': 0.3, 'hold': 48} ...]`
- `2026-12-17T03:46:06.1555478Z Crypto: 29/14` / `Forex: 10/10` / `Stocks: 0/12 (market_open=False)` / `Total: 39 updated`
- `2026-12-17T03:46:06.6247439Z Tracked: 3 positions` / `Auto-closed: 0`
- Gate: `| Fetch live prices | success |` ... `O_PORTFOLIO: success` then `# all 7 masked steps succeeded`.
- Full pipeline executed (fetch, track, scan, execute, expire, Kelly, summary) all success. VERIFIED.

## PROVISIONAL_GREEN (green badge real, but core action did not fire this run)

### tv-paper-tpsl-watchdog - run 49974481528 - PROVISIONAL_GREEN
- `2026-12-17T04:17:59.5888196Z No positions snapshot yet — watchdog in standby mode.`
- `2026-12-17T04:17:59.588 | Upstream agent with TV desktop access must produce this file.`
- The workflow ran to completion (exit 0) but entered **standby** because `alpha_engine/data/tv_paper_positions_snapshot.json` does not exist; no TP/SL audit actually executed. The green badge reflects the standby path, not an audit. Upstream snapshot producer should be confirmed alive.

## Notes / minor observations
- **secret-rotation-reminder** run 46615989161: created issue #1254 (December 2026) and closed superseded #1167 — functional. Minor: `could not add label: 'security' not found` (label missing on repo). Not blocking.
- No hard failures in this batch; the two problems surfaced in T251 (sec-edgar-fetch jq path, refresh-creator masked 500) remain open and were not re-reviewed here.
