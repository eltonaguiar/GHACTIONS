# badge-only T182 - `goldmine-tracker`

- run: [49234132594](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49234132594)
- event: schedule created `2026-12-14T07:18:47Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T07:18:52.1476153Z Archive response: {"ok":false,"error":"Unauthorized"}`
- supporting: `2026-12-14T07:18:52.5256556Z Health check response: {"ok":false,"error":"Unauthorized"}`
- supporting: `2026-12-14T07:18:53.7104174Z Active alerts: 14`
- supporting: `2026-12-14T07:18:53.7104627Z  Goldmine tracker maintenance complete`
- note: SILENT_FAILURE: archive + check_health both return Unauthorized on every run; archive curl has no key param and SM_ADMIN_KEY maps to secrets.LIVE_MONITOR_KEY; all curls soft-failed with || echo and no ok:true assertion so the badge stays green. Recurrence: 49188892972, 49148334782, 48850051161 Unauthorized; 48493212095, 48376238523, 48012510656, 47686375238 returned bare <br />. Maintenance works, active_alerts=14 unchanged. Issue #2300.
- run id resolved from this workflow's own `goldmine-tracker.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 10:40 EST
