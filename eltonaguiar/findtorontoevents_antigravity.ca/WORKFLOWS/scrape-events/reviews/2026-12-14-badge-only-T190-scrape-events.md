# badge-only T190 - `scrape-events`

- run: [49216850618](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49216850618)
- event: schedule created `2026-12-14T05:05:45Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T05:10:14.4860753Z   "error": "Database connection failed: Access denied for user 'ejaguiar1_events'@'localhost' (using password: YES)"`
- supporting: `2026-12-14T05:10:12.9296143Z Total unique events scraped: 5330`
- supporting: `2026-12-14T05:10:14.4850976Z Saved 16153 events to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/events.json`
- supporting: `2026-12-14T05:10:29.4154531Z Pushed successfully on attempt 1`
- supporting: `2026-12-14T05:10:29.4157918Z Push attempt 1 failed, retrying...`
- supporting: `2026-12-14T05:10:40.9614871Z Database sync triggered successfully`
- note: SILENT_FAILURE (DB sync leg) — issue #2319. 2 crons, 255 runs total: the 05:05Z daily run scrapes and commits; the 03:59Z schedule is a seasonal gate that skips unless local time is 23:58 ('Skipping inactive seasonal cron'). Scrape succeeded (5,330 unique scraped, 16,153 saved to events.json, commit 492ff43d pushed). DB sync failed: chunk 1 of 150 -> 1045 Access denied for user 'ejaguiar1_events'@'localhost', duplicate finder same error, DB stats all 0 — yet step echoes 'Database sync triggered successfully' and the run is green. Measured 5/5 daily runs 2026-12-10..14 with the same denial. Same rotation window as #2214. Cosmetic: push loop prints 'Push attempt 1 failed, retrying...' in the same second as 'Pushed successfully on attempt 1' (does not break on success).
- run id resolved from this workflow's own `scrape-events.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:40 EST
