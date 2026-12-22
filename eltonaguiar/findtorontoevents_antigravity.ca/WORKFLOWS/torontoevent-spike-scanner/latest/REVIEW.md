# torontoevent-spike-scanner — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 51029773763 (schedule, created 2026-12-22T10:06:12Z, completed 2026-12-22T10:07:08Z, conclusion success, head `f591c89bf437`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T10:36:00Z

## Cited log lines

```
scan	Trigger Spike Scan	2026-12-22T10:06:34.0188837Z spike_scan attempt 1: {"ok":true,"action":"scan_all","crypto":{"count":0,"spikes":[],"scanned":106,"errors":[]},"stocks":{"count":0,"spikes":[],"scanned":30,"errors":[]},"forex":{"count":0,"spikes":[],"scanned":17,"errors"
scan	Trigger Pattern Build	2026-12-22T10:06:34.5675783Z pattern_build attempt 1: {"ok":true,"action":"build","built":37,"pairs_analyzed":37,"errors":[],"elapsed":"0.09s","tag":"CURSORCODE_Feb152026"}
scan	Check Status	2026-12-22T10:07:04.5999744Z Spike Scanner Status (torontoevent.net):
scan	Check Status	2026-12-22T10:07:04.8342629Z {"ok":true,"engine":"Multi-Asset Spike Scanner","version":"CURSORCODE_Feb152026","active_spikes":652,"total_scans":652,"baselines":1031,"last_scan":"2026-12-22 09:06:56","breakdown":[{"asset_class":"CRYPTO","severity":"ALERT","cnt":"105"},{"asset_class":"CRYPTO","severity":"URGENT","cnt":"56"},{"asset_class":"CRYPTO","severity":"WATCH","cnt":"163"},{"asset_class":"STOCK","severity":"ALERT","cnt":"45"},{"asset_class":"STOCK","severity":"URGENT","cnt":"4"},{"asset_class":"STOCK","severity":"WATCH"
scan	Check Status	2026-12-22T10:07:04.8344102Z Pair Fingerprint Status (torontoevent.net):
scan	Check Status	2026-12-22T10:07:05.2531403Z {"ok":true,"engine":"Pair Fingerprint Engine","version":"CURSORCODE_Feb152026","fingerprints":37,"active_alerts":0,"last_build":"2026-12-22 10:06:34","last_scan":"never","asset_breakdown":[{"asset_class":"CRYPTO","pairs":"27","avg_wr":0},{"asset_class":"FOREX","pairs":"8","avg_wr":0},{"asset_class":"STOCK","pairs":"2","avg_wr":0}],"methodology":"Per-pair behavioral profiling. Unlike generic indicator strategies, this engine studies each asset's unique patterns: mean-reversion tendency, momentum 
```

## What this establishes

The scan endpoint now answers `"ok":true` (crypto 106 / stocks 30 / forex 17 scanned, `errors: []`), the pattern build returns `"ok":true` (37 pairs), and the status endpoints show 652 active spikes, 1031 baselines and 37 fingerprints.
The 2026-12-16 RED on run 49715576235 (HTTP 500 empty body from `spike_scanner.php?action=scan`) is resolved. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-postfix.md`.
