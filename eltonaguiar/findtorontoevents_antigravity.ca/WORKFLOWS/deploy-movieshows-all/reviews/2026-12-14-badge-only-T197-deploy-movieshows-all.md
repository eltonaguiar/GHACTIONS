# badge-only T197 - `deploy-movieshows-all`

- run: [48200469198](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48200469198)
- event: workflow_dispatch created `2026-12-09T00:56:23Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-09T01:05:59.3662416Z Verified https://findtorontoevents.ca/MOVIESHOWS2/api/get-movies.php`
- supporting: `2026-12-09T01:05:55.6882553Z VERIFIED https://findtorontoevents.ca: {"ratings_verified": 19}`
- supporting: `2026-12-09T01:05:58.4286210Z VERIFIED https://torontoevent.net: {"ratings_verified": 19}`
- supporting: `2026-12-09T01:05:59.3605932Z Verified 5000 titles`
- supporting: `2026-12-09T01:05:59.9025083Z Verified 5138 titles`
- supporting: `2026-12-09T01:06:03.9414386Z Verified https://torontoevent.net/MOVIESHOWS3/api/get-movies.php`
- note: GREEN_VERIFIED — dispatch-only full MOVIESHOWS2+MOVIESHOWS3 deploy (no cron, 33 runs). Run 48200469198 (01:04Z): files uploaded over FTP_TLS with remote size re-read (ftp.size) and mismatch raised on difference, then live verification on all three domains: findtorontoevents.ca, tdotevent.ca, torontoevent.net. Each domain: MOVIESHOWS2 API returns 5000 titles and MOVIESHOWS3 returns 5138 titles (assert success and movies list non-empty inside the step itself); ratings refresh reported ratings_verified 19 on findtorontoevents.ca and torontoevent.net. Private .movies-db-private/credentials.php is HTTP-403 blocked on each domain (step exits 1 otherwise). No warning/error lines after the verification block.
