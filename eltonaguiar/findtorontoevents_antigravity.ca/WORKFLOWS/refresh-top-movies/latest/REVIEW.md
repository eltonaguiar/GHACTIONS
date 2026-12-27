# refresh-top-movies — GREEN_VERIFIED
**Review:** 2026-12-08 22:55:16 (in-parent batch)
**Verdict:** GREEN_VERIFIED — parallel review: recent runs success.
**Next run must show:** success.

## 2026-12-27 batch-106 re-verification

Verdict stays `GREEN_VERIFIED`; this is now backed by run id + runtime log, not the badge. Run **52034278478** resolved from this workflow's own runs endpoint: event `schedule`, head branch `main`, head sha `9f837d6a5c743f94643c3b93de5f3a9a0d72a2c5`, created 2026-12-27T00:52:56Z, conclusion `success` (job `refresh` 160887848550, success).

- `2026-12-27T00:54:00.6535476Z   Total:        60 movies, 58 with trailers`
- `2026-12-27T00:54:00.6536380Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/TORONTOEVENTS_ANTIGRAVITY/shared/top-movies.json (39,376 bytes)`
- `2026-12-27T00:54:00.9717746Z [main 576ca138] Auto-refresh top movies data (2026-12-27 00:54 UTC) [skip ci]`

Note: the only warning in the run is downstream saturation, not a failure of this workflow: `deploy-movieshows-all.yml is 'disabled_manually', not active - top-movies data was committed, but no MovieShows deploy was triggered`.
