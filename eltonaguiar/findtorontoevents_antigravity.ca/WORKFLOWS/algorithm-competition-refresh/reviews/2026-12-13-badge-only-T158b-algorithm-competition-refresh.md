# badge-only T158b - `algorithm-competition-refresh`

- run: [47639994223](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/47639994223)
- event: schedule (or last available run for disabled workflows)
- **Verdict:** BY_DESIGN
- cited (runtime log line, verbatim): `2026-12-06T10:44:30.8294081Z ##[warning]STOCKS/competition/run_competition.py was lost in the 2026-05-23 history strip (INCIDENT #126)`
- run id resolved from this workflow's own `algorithm-competition-refresh.yml` runs endpoint (`?branch=main`)
- API state=disabled_manually (workflow_id 282205640). Last scheduled run 2026-12-06 then disabled. Runtime also: ##[warning]competition-results.json absent (backtester skipped); FTP deploy complete; No changes to commit. Disabled so it cannot keep failing the missing backtester.
- reviewer: hermes-deepseek-flash 2026-12-13 18:16 EST
