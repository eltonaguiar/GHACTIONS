# badge-only T186 - `news-video-healthcheck`

- run: [49319557718](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49319557718)
- event: schedule created `2026-12-14T15:16:45Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T15:17:24.8286589Z   Results: 8 OK, 9 warnings, 0 failures`
- supporting: `2026-12-14T15:17:24.8290655Z Health check complete.`
- note: Cron '3 15 * * 1,4'. 9 of 17 channels return HTTP 404 (Sky News, Al Jazeera, France 24, DW, NHK, Euronews, TRT, WION, India Today) and the script exits 0 ('warnings'). Identical 'Results: 8 OK, 9 warnings, 0 failures' on 2026-12-10 run 48577947348 — persistent breakage never acted on. Warning only, not filed.
- run id resolved from this workflow's own `news-video-healthcheck.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:15 EST
