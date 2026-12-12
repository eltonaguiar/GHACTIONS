# badge-only AC — `audit-dashboard`

- run: [48867523663](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48867523663)
- event: `schedule` created `2026-12-11T20:19:09Z`
- verdict: GREEN_VERIFIED_WITH_FLAKINESS
- cited (post-endgroup runtime output): `findtorontoevents.ca/audit: 200`
- note: Latest COMPLETED run 48867523663 succeeded (20:19:09Z -> 21:11:48Z), ending with live URL checks GitHub Pages/findtorontoevents.ca/torontoevent.net/investments all 200. However the following scheduled run 48907636817 has failed attempts and was on run_attempt 3 (in_progress, updated 02:53:51Z) at review time; its attempt-2 log carried 'pm_momentum emitted 0 rows because upstream fetch/parse FAILED (20 error(s)): HTTP 410 ... clob.polymarket.com/prices-history'. HTTP 410 from Polymarket is already documented in alpha-engine-live REVIEW and WORKFLOW_DEEP_AUDIT — not new, but it is now recurring in audit-dashboard too.
- run id resolved from this workflow's own `/actions/workflows/audit-dashboard.yml/runs?branch=main`
- reviewer: hermes-deepseek-flash / badge-only batch AC 2026-12-11T21:55-05:00
