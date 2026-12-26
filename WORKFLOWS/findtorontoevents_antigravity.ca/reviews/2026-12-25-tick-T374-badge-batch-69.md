# Tick T374 - badge batch 69 (8 rows adjudicated: 7 GREEN_VERIFIED, 1 SILENT_FAILURE)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 23:25 EST (2026-12-26 04:25Z)
- Method: GitHub REST API healthy this tick (core 4665), so each run id was resolved from that workflow's OWN `gh run list --workflow <file> --branch main` and each log read with `gh run view <id> --log`. Every quoted line below is timestamped runtime output; ANSI-coloured echoed `run:` blocks were rejected. No subagent reports were used.
- Rows continue the alphabetical walk after hyro-bridge-regen (batch 68): hyro-daily, incidents-enhancements-nightly, incubator-pipeline, incubator-strategies, index-creator-content, insider-trades-refresh, kalshi-snapshot, kimi-feb172026-live.
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; SILENT_FAILURE = green run that swallows a real error in a live path; BY_DESIGN = the workflow cannot run by construction; FAILURE_VISIBLE = the badge is red and the log says why.

## Verdicts

### 1. hyro-daily - run 51789764336 (schedule, success, 2026-12-25T13:06Z) - GREEN_VERIFIED
```
2026-12-25T13:07:44.6374351Z   Total active picks scanned:  20
2026-12-25T13:07:44.6374628Z   Passed Hyro gates:           0
2026-12-25T13:07:44.6374903Z   Rejected:                    20
2026-12-25T13:07:44.6377656Z   winrate_filter mode=disabled normalized=0 would_reject_conf=0 would_reject_blacklist=0 admitted=0/0
2026-12-25T13:07:44.6378146Z   prop_challenge_gate mode=shadow accepted=0 rejected=0 breaches=0 by_reason={}
2026-12-25T13:10:10.8354376Z Saved 35 result rows -> audit_dashboard/data/hyro_backtest_results.json
2026-12-25T13:10:12.3772988Z Artifact hyro-json-51789764336 has been successfully uploaded! Final size is 4273 bytes. Artifact ID is 17850480999
```
Notes: daily. Filter ran over 20 active picks (all rejected by gates), the prop_challenge_gate summary line was present so its own guard passed, a 6-month backtest saved 35 rows and the picks+backtest artifact was uploaded. Zero admissions is a gate outcome, not a masked error.

### 2. incidents-enhancements-nightly - run 51727815164 (schedule, success, 2026-12-25T04:54Z) - GREEN_VERIFIED (caveat)
```
2026-12-25T04:55:55.5618756Z Target host: ***  user: ***  uploads: 23  dry-run: False
2026-12-25T04:55:55.5640381Z   OK    https://findtorontoevents.ca/audit/data/money_ready_verdict.json  (HTTP 206 · bytes 0-0/52052)
2026-12-25T04:55:55.5655071Z   OK    https://findtorontoevents.ca/audit2/data/ueps_picks.json  (HTTP 206 · bytes 0-0/85722)
2026-12-25T04:55:55.5656691Z 19 uploaded, 0 failed, 4 skipped (local missing)
```
Notes: nightly. 19 files uploaded over FTP and every one re-verified by HTTP GET against the live URL. CAVEAT: 4 uploads skipped because the files were not built on this runner (`claudes_test_dashboard.json`, `regime_report.json` x2 mirrors) - the manifest reports them as SKIP, not failure.

### 3. incubator-pipeline - run 51742725547 (schedule, success, 2026-12-25T06:51Z) - GREEN_VERIFIED
```
2026-12-25T06:57:36.1720379Z Connecting to *** (***) attempt 1/3 timeout=30s...
2026-12-25T06:57:36.1721036Z Connected
2026-12-25T06:57:36.1724251Z Deployed 3 files to ***
2026-12-25T06:57:36.2025487Z  Dashboard: https://findtorontoevents.ca/findcryptopairs/incubator.html
```
Notes: daily. FTP connect succeeded on attempt 1 and 3 files (dashboard HTML + 2 JSON data files) were deployed to the mirror.

### 4. incubator-strategies - run 51895454220 (schedule, success, 2026-12-26T04:15Z) - GREEN_VERIFIED
```
2026-12-26T04:16:51.2852328Z Incubator Strategies v1.0 -- 5 strategies
2026-12-26T04:16:51.2856982Z Scanning 20 symbols...
2026-12-26T04:16:51.2857215Z Generated 3 pick(s)
2026-12-26T04:16:51.2858636Z Wrote 3 picks to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/incubator_picks.json
2026-12-26T04:16:51.7457843Z [main d3299d61] data: incubator strategy picks 2026-12-26T04:16:51Z [skip ci]
2026-12-26T04:16:58.5858114Z Pushed successfully on attempt 1
```
Notes: 2-hourly. 5 strategies scanned 20 symbols, produced 3 picks (all ttm_squeeze_carter shorts), committed and pushed on attempt 1.

### 5. index-creator-content - run 51892807486 (schedule, success, 2026-12-26T03:50Z) - GREEN_VERIFIED (caveat)
```
2026-12-26T03:51:11.8274959Z ✓ batch1: HTTP 200 on attempt 1 (4781 bytes)
2026-12-26T03:51:11.8672002Z     "total_creators_in_db": 130,
2026-12-26T03:51:11.8672512Z     "creators_processed": 15,
2026-12-26T03:52:34.4334513Z ✓ batch3: HTTP 200 on attempt 1 (9183 bytes)
2026-12-26T03:54:49.6021505Z     "ok": true,
2026-12-26T03:54:49.6439151Z 0: arithmetic syntax error in expression (error token is "0
2026-12-26T03:54:49.6447645Z Total new content added: 0
```
Notes: daily. All 5 batches (75 creators of 130) returned HTTP 200 with `ok: true` and `errors: 0`. CAVEAT: the summary block does `$(( ))` arithmetic on multi-line JSON fragments, so it prints `arithmetic syntax error in expression` and its per-batch counters are garbage - the `ANY_FAIL` aggregate gate therefore cannot be trusted to detect a failed batch. The underlying indexing succeeded this run, but the summary/gate is broken.

### 6. insider-trades-refresh - run 50797305127 (schedule, success, 2026-12-21T12:08Z) - GREEN_VERIFIED (caveat)
```
2026-12-21T14:53:31.9871035Z 2026-12-21 14:53:31 [insider_tracker] INFO: WMT: Found 17 transactions from 12 Form 4 filings
2026-12-21T14:53:32.0614838Z 2026-12-21 14:53:32 [refresh_insider_trades] WARNING: XLB: no CIK
2026-12-21T14:53:45.4766897Z 2026-12-21 14:53:45 [refresh_insider_trades] INFO: Done | tickers ok=119 fail=34 | rows upserted=1665 | open-market BUYS (P)=26
```
Notes: weekly (last run 4 days ago, on the self-hosted gx10 arm64 runner). 119 tickers fetched, 1665 rows upserted, 26 open-market buys. CAVEAT: 34 tickers failed, dominated by ETFs reported as `no CIK` - data for those symbols is silently absent from the table.

### 7. kalshi-snapshot - run 51872186772 (schedule, success, 2026-12-26T00:39Z) - GREEN_VERIFIED
```
2026-12-26T00:41:14.9686976Z 	new file:   data/kalshi_snapshots/20261226T004108Z.json
2026-12-26T00:41:15.2203621Z [main 15456029c] chore(kalshi): refresh sports market snapshot [skip ci]
2026-12-26T00:41:15.2204168Z  1 file changed, 9934 insertions(+)
2026-12-26T00:41:17.9027438Z Pushed successfully on attempt 1
```
Notes: 6-hourly. Fresh sports-market snapshot (9934 lines of JSON) committed and pushed on attempt 1, with the hub-vintage and source-reversion guards passing before push.

### 8. kimi-feb172026-live - run 51884843130 (schedule, success, 2026-12-26T02:35Z) - SILENT_FAILURE
```
2026-12-26T02:37:13.5009199Z WARNING:crypto_acceleration_engine:Binance klines BTCUSDT attempt 1: HTTP 451
2026-12-26T02:37:15.6065075Z WARNING:crypto_acceleration_engine:Binance klines BTCUSDT attempt 3: HTTP 451
2026-12-26T02:37:47.2660169Z INFO:live_scanner:Saved 0 signals to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/KIMI_FEB172026/data/latest_signals.json
2026-12-26T02:37:47.2666296Z Signals generated: 0
2026-12-26T02:38:05.6156255Z 2026-12-26 02:38:05,615 - TOTAL SIGNALS: 0
```
Notes: 30-min cadence, live trading system. All 15 scanned symbols got HTTP 451 from Binance on all 3 attempts (45 warnings), there is no fallback exchange in this workflow (no Coinbase/Kraken/data-api.binance.vision lines at all), and the run still reports success with 0 signals. The signal generator is effectively blind while the badge stays green - same defect class as open PR #2782 (overnight-mutations), which fixed it elsewhere. Warnings are printed but nothing fails or alerts. Follow-up candidate: apply the same binance.vision/Coinbase fallback here.
