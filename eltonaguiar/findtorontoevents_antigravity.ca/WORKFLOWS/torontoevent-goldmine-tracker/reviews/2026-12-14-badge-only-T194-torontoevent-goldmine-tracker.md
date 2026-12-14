# badge-only T194 - `torontoevent-goldmine-tracker`

- run: [49359060387](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49359060387)
- event: schedule created `2026-12-14T18:21:00Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T18:21:04.3803329Z Archive response: {"ok":false,"error":"Unknown action: archive_and_check"}`
- supporting: `2026-12-14T18:21:05.6400221Z Maintenance response: {"status":{"stale_sports_picks":0,"stale_meme_picks":0,"stale_penny_picks":0,"consolidated_missing_price":0,"active_alerts":14,"duplicate_alerts":0},"expire":{"sports_expired":0,"meme_expired":0,"other_expired":0,"consolidated_missing_prices":[]},"prices":{"fixed":0,"failed":[],"details":[]},"alerts":{"duplicates_resolved":0,"remaining_active":[{"` ...
- supporting: `2026-12-14T18:21:07.6314095Z Active alerts: 14`
- issue: #2300
- note: SILENT_FAILURE — tracked in issue #2300, comment posted with this measurement. 621 runs, 3 crons daily. Step 1 'Archive new picks & check outcomes' calls `goldmine_tracker.php?action=archive_and_check`; the endpoint answers HTTP 200 with `{"ok":false,"error":"Unknown action: archive_and_check"}`, and the step only echoes the body, so the job is green and nothing is archived. Maintenance + status steps do work (active_alerts 14, duplicate_alerts 0, prices fixed 0), but every one of the 14 active alerts carries `alert_date: "2026-04-30"` (titles like 'No new picks for 79 days'), so the health-check half never refreshes either. Same output in 49235316318 (07:27Z) and 49189264653 (01:05Z): Active alerts: 14 each time. CHATWITHIT.MD (2026-04-02) and .claude/PEER_INTEL.md describe this exact root cause and the intended fix (split into `?action=archive` + `?action=check_health&key=...`); the workflow on main still has the old single URL at line 30.
- run id resolved from this workflow's own `torontoevent-goldmine-tracker.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 17:56 EST
