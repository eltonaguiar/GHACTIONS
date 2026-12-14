# badge-only T191 - `spike-scanner`

- run: [49385747415](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49385747415)
- event: schedule created `2026-12-14T20:31:12Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T20:31:15.6018901Z {"ok":false,"error":"Unauthorized"}Spike scan triggered`
- supporting: `2026-12-14T20:31:15.9846482Z {"ok":false,"error":"Unauthorized"}Pattern build triggered`
- supporting: `2026-12-14T20:31:46.2123248Z {"ok":true,"engine":"Multi-Asset Spike Scanner","version":"CURSORCODE_Feb152026","active_spikes":0,"total_scans":0,"baselines":82,"last_scan":"never","breakdown":[],"asset_classes":["CRYPTO","STOCK","FOREX"],"m`
- supporting: `2026-12-14T20:31:46.4321394Z {"ok":true,"engine":"Pair Fingerprint Engine","version":"CURSORCODE_Feb152026","fingerprints":47,"active_alerts":0,"last_build":"2026-04-30 03:01:02","last_scan":"never","asset_breakdown":[{"asset_class":"CRYPT`
- note: SILENT_FAILURE — issue #2324. Cron `26 */2 * * *`, 2,438 runs. Workflow env maps SM_ADMIN_KEY from secrets.LIVE_MONITOR_KEY; both trigger curls return `{"ok":false,"error":"Unauthorized"}` and are masked by `|| true` + `echo "... triggered"`. Status endpoints show total_scans 0, last_scan "never", last_build 2026-04-30 03:01:02. Persistent in one sampled run per day 2026-12-06..2026-12-14 (9/9): 12-06 (47710252247) scan Unauthorized while build ok; 12-10 (48663085783) onward both Unauthorized. Follow-up to closed #2090/#2083. No literal key reproduced here.
- run id resolved from this workflow's own `spike-scanner.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:11 EST
