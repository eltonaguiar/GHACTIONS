# badge-only T197 - `deploy-movieshows2`

- run: [45780040964](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45780040964)
- event: workflow_dispatch created `2026-11-26T08:03:57Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-11-26T08:04:23.1158587Z db-config.php: uploaded 2886 B`
- supporting: `2026-11-26T08:04:23.3601648Z GET  movies.php?action=stats -> HTTP 200`
- supporting: `2026-11-26T08:04:23.9341668Z GET  get-movies.php -> HTTP 200`
- supporting: `2026-11-26T08:04:24.0750119Z OPTIONS movies.php -> HTTP 204`
- supporting: `2026-11-26T08:04:24.1973024Z OPTIONS get-movies.php -> HTTP 204`
- note: GREEN_VERIFIED — dispatch-only hotfix (no cron, 2 runs, both 2026-11-26). Run 45780040964: db-config.php uploaded to /findtorontoevents.ca/movieshows2/api (2886 B) over FTP, then the two PHP APIs smoke-tested from the runner: GET movies.php?action=stats -> HTTP 200, GET get-movies.php -> HTTP 200, OPTIONS preflight -> HTTP 204 for both. Scope is a single config file upload; the workflow has not run since 2026-11-26 (dispatch-only, no schedule), so its green badge reflects a one-off Nov 26 hotfix rather than a monitored pipeline.
