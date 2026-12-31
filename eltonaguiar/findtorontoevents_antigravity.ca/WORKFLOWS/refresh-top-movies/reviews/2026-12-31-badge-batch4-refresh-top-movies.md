# Badge batch 4 - refresh-top-movies - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52967160369 (newest on main; conclusion success, created 2026-12-31T12:46:12Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow refresh-top-movies.yml --branch main`; log read with `gh run view 52967160369 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
  Now Playing: resolved 15/15 trailers
  [WARN] Failed to fetch https://www.the-numbers.com/weekend-box-office-chart: <urlopen error timed out>
Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/TORONTOEVENTS_ANTIGRAVITY/shared/top-movies.json (39,483 bytes)
##[warning]deploy-movieshows-all.yml is 'disabled_manually', not active - top-movies data was committed, but no MovieShows deploy was triggered. Re-enable that workflow in Actions if the deploy should run.
```

## Mechanism

TMDB now-playing/trending/top-rated/popular each returned 15 movies, 30/30 trailers resolved, and a 39,483-byte top-movies.json was written, committed (110/110 lines) and pushed on attempt 1. Two degraded legs, both warned rather than masked: The Numbers box-office scrape timed out so the Box Office section is 0 movies, and the downstream MovieShows deploy is skipped because deploy-movieshows-all.yml is disabled_manually (owner action).

## Next run must show

Box Office > 0 (or that leg removed) once the-numbers.com is reachable; if the MovieShows deploy is wanted, re-enable deploy-movieshows-all.yml and expect the dispatch line instead of the disabled warning.
