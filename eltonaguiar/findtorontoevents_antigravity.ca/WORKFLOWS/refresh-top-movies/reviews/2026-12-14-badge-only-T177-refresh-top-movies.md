# badge-only T177 - `refresh-top-movies`

- run: [49232616210](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49232616210)
- event: schedule created `2026-12-14T07:07:51Z`
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-14T07:08:38.4244092Z [main b2833c97] Auto-refresh top movies data (2026-12-14 07:08 UTC) [skip ci]`
- supporting: `2026-12-14T07:08:38.2089501Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/TORONTOEVENTS_ANTIGRAVITY/shared/top-movies.json (39,426 bytes)`
- supporting: `2026-12-14T07:08:43.5275979Z Pushed successfully on attempt 1`
- supporting: `2026-12-14T07:08:44.6528864Z ##[warning]deploy-movieshows-all.yml is 'disabled_manually', not active - top-movies data was committed, but no MovieShows deploy was triggered. Re-enable that workflow in Actions if the deploy should run.`
- Terminal: Real side effect: scraper wrote top-movies.json (39,426 B), committed b2833c97 (106 insertions, 102 deletions) and pushed. WARNING, not failure: the MovieShows deploy target deploy-movieshows-all.yml is disabled_manually, so the fresh data never reaches the site. The workflow deliberately downgraded that 422 to a warning on 2026-12-11 (documented in the YAML), which means a green run no longer implies the data was published. Owner action: re-enable deploy-movieshows-all.yml or this pipeline is commit-only.
- run id resolved from this workflow's own `refresh-top-movies.yml` runs endpoint (`--event schedule`)
- reviewer: hermes-deepseek-flash 2026-12-14 04:55 EST
