# Review: audit3-health
**Verdict: GREEN_VERIFIED** · Run id **48361691696** (#49, schedule, 2026-12-09T17:26Z)
## What I checked (log pulled: yes, 34,821 chars)
- **Product**: `denial rows: 3910 | first 2026-11-19T21:04:52Z | last 2026-12-09T17:11:12Z` - a real corpus with a time window, plus a live finding: `P0 E13: Stamp gate inputs at issue time (at_issue_* present on 215/3500 rows)` i.e. 6% coverage.
- **Performance**: 0.6 min, attempt 1.
- **Caching**: no pip installs at all, so caching is N/A. Correct not to cache.
- **Skipped runs**: 20/20 success in the last 20 schedule runs.
## Note
The workflow is producing a health report that itself reports a 6% instrumentation gap (215/3500 rows stamped). That is the product working; the gap is upstream.
