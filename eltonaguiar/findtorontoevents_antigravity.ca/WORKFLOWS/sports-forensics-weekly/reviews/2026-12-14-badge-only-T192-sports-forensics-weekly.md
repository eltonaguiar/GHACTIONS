# badge-only T192 - `sports-forensics-weekly`

- run: [42575069885](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/42575069885)
- event: schedule created `2026-11-09T06:45:58Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-11-09T06:46:23.4041343Z ok: True segments: 31`
- supporting: `2026-11-09T06:46:23.7864227Z ok: True daily_rows: 13`
- supporting: `2026-11-09T06:46:24.7952876Z validate_sports_api_schema: OK https://findtorontoevents.ca/live-monitor/api/`
- note: GREEN_VERIFIED — workflow_state disabled_manually (retired 2026-11-28 with the sports scrapping; weekly Monday cron commented out, dispatch kept). Last run 42575069885 (2026-11-09, week before retirement) did real read-only work: segments 31, daily_rows 13, schema validator OK. Identical ok:True segments: 31 in 41401868044 and 40283988202. No issue opened.
- run id resolved from this workflow's own `sports-forensics-weekly.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:46 EST
