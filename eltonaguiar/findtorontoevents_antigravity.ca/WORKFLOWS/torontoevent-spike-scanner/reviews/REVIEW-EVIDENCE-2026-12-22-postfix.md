# torontoevent-spike-scanner — post-fix re-review 2026-12-22

**Verdict: GREEN_VERIFIED**

**Run:** 51029773763 (event: schedule, attempt 1, created 2026-12-22T10:06:12Z, completed 2026-12-22T10:07:08Z, conclusion: success, head `f591c89bf437`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 10:36 EST (2026-12-22T10:36:00Z)

## Why the 2026-12-16 RED is resolved

The defect recorded against run 49715576235 (2026-12-16T04:07:04Z, conclusion `failure`) was an HTTP 500 with an empty body from `spike_scanner.php?action=scan`:

```
scan	Trigger Spike Scan	2026-12-16T04:24:38.1682085Z spike_scan: 
scan	Trigger Spike Scan	2026-12-16T04:24:38.1715204Z ##[error]Spike scan rejected or failed (body above). Reconcile secrets.LIVE_MONITOR_KEY with the server-side key. Ref #2324.
scan	Trigger Spike Scan	2026-12-16T04:24:38.1734601Z ##[error]Process completed with exit code 1.
```

## Cited log lines (run 51029773763)

```
scan	Trigger Spike Scan	2026-12-22T10:06:34.0188837Z spike_scan attempt 1: {"ok":true,"action":"scan_all","crypto":{"count":0,"spikes":[],"scanned":106,"errors":[]},"stocks":{"count":0,"spikes":[],"scanned":30,"errors":[]},"forex":{"count":0,"spikes":[],"scanned":17,"errors"
scan	Trigger Pattern Build	2026-12-22T10:06:34.5675783Z pattern_build attempt 1: {"ok":true,"action":"build","built":37,"pairs_analyzed":37,"errors":[],"elapsed":"0.09s","tag":"CURSORCODE_Feb152026"}
scan	Check Status	2026-12-22T10:07:04.5999744Z Spike Scanner Status (torontoevent.net):
scan	Check Status	2026-12-22T10:07:04.8342629Z {"ok":true,"engine":"Multi-Asset Spike Scanner","version":"CURSORCODE_Feb152026","active_spikes":652,"total_scans":652,"baselines":1031,"last_scan":"2026-12-22 09:06:56","breakdown":[{"asset_class":"CRYPTO","severity":"ALERT","cnt":"105"},{"asset_class":"CRYPTO","severity":"URGENT","cnt":"56"},{"asset_class":"CRYPTO","severity":"WATCH","cnt":"163"},{"asset_class":"STOCK","severity":"ALERT","cnt":"45"},{"asset_class":"STOCK","severity":"URGENT","cnt":"4"},{"asset_class":"STOCK","severity":"WATCH"
scan	Check Status	2026-12-22T10:07:04.8344102Z Pair Fingerprint Status (torontoevent.net):
scan	Check Status	2026-12-22T10:07:05.2531403Z {"ok":true,"engine":"Pair Fingerprint Engine","version":"CURSORCODE_Feb152026","fingerprints":37,"active_alerts":0,"last_build":"2026-12-22 10:06:34","last_scan":"never","asset_breakdown":[{"asset_class":"CRYPTO","pairs":"27","avg_wr":0},{"asset_class":"FOREX","pairs":"8","avg_wr":0},{"asset_class":"STOCK","pairs":"2","avg_wr":0}],"methodology":"Per-pair behavioral profiling. Unlike generic indicator strategies, this engine studies each asset's unique patterns: mean-reversion tendency, momentum 
```

## Side effect / output

The workflow writes no repo file; the output lives in server-side MySQL (`ss_spikes`, `ss_baselines`) and is read through the live-monitor API.
The run's own status calls show the scanner and the pair-fingerprint engine alive: `active_spikes` 652, `total_scans` 652, `baselines` 1031, `last_scan` "2026-12-22 09:06:56"; `fingerprints` 37, `last_build` "2026-12-22 10:06:34".
The `count: 0` spikes in the scan response is the normal result at that moment (no spike above threshold in the second the scan ran); the status endpoint shows 652 active spikes and 1031 baselines, so the data path is not empty.
Consecutive successful runs on main: 51023364509 (2026-12-22T09:33:28Z), 51029773763 (2026-12-22T10:06:12Z); an earlier one 51011876120 (2026-12-22T08:33:46Z) is cited in the output_chain record.

## Whole-log scan (promotion condition 3: no other producer failed)

`gh run view 51029773763 --log` = 134 lines.
Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error` returned 10 lines, all inside the echoed shell script source (lines 32-104 are the `##[group]Run ...` body that defines the challenge retry and `echo "::error::..."` handlers); no error line was executed.

## Method

Run id resolved from this workflow's own `/actions/workflows/torontoevent-spike-scanner.yml/runs?branch=main` listing. Every cited line was checked as an exact substring of `gh run view 51029773763 --log` at 2026-12-22T10:36:00Z.
