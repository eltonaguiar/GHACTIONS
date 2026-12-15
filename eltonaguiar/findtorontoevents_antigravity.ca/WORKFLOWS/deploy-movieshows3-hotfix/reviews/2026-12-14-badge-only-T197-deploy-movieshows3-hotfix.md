# badge-only T197 - `deploy-movieshows3-hotfix`

- run: [45777640745](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45777640745)
- event: workflow_dispatch created `2026-11-26T07:45:03Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-11-26T07:45:42.8820853Z Deployed index.html to findtorontoevents.ca`
- supporting: `2026-11-26T07:45:42.8828819Z Deployed freestyle-search.php to findtorontoevents.ca`
- supporting: `2026-11-26T07:45:50.6941678Z Deployed index.html to torontoevent.net`
- supporting: `2026-11-26T07:45:50.9711909Z https://findtorontoevents.ca/MOVIESHOWS3/ -> HTTP 200`
- supporting: `2026-11-26T07:45:51.5299293Z https://torontoevent.net/MOVIESHOWS3/ -> HTTP 200`
- note: GREEN_VERIFIED — dispatch-only hotfix (no cron, 3 runs, all 2026-11-26). Run 45777640745: 11 files (index.html, fetch_new_content.php, api_status.php, .htaccess, get-movies.php, check-session.php, db-config.php, test-db.php, freestyle-search.php, add-movies-batch.php) deployed to findtorontoevents.ca/MOVIESHOWS3 and to torontoevent.net/MOVIESHOWS3, each printing a Deployed <name> line; then both landing pages returned HTTP 200 from the runner. Last run 2026-11-26 — dispatch-only, so no badge has been minted since; nothing monitors MOVIESHOWS3 drift after this hotfix.
