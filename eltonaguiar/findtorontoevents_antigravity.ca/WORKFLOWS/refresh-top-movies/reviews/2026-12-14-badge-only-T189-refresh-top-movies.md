# badge-only T189 - `refresh-top-movies`

- run: [49364948448](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49364948448)
- event: schedule created `2026-12-14T18:49:42Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T18:50:20.8897790Z   Total:        60 movies, 58 with trailers`
- supporting: `2026-12-14T18:50:20.8898370Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/TORONTOEVENTS_ANTIGRAVITY/shared/top-movies.json (39,297 bytes)`
- supporting: `2026-12-14T18:50:30.5022856Z Pushed successfully on attempt 1`
- supporting: `2026-12-14T18:50:32.5209134Z ##[warning]deploy-movieshows-all.yml is 'disabled_manually', not active - top-movies data was committed, but no MovieShows deploy was triggered. Re-enable that workflow in Actions if the deploy should run.`
- note: Cron `44 */6 * * *`, 826 runs total. Scraper refreshed TORONTOEVENTS_ANTIGRAVITY/shared/top-movies.json (39,297 B; 60 movies, 58 with trailers) and pushed on attempt 1. Warnings: '[WARN] No box office data parsed from The Numbers' (degraded box-office leg, list still written); deploy-movieshows-all.yml is disabled_manually so the dispatch was skipped by design (data committed, no MovieShows deploy). No errors or tracebacks.
- run id resolved from this workflow's own `refresh-top-movies.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:12 EST
