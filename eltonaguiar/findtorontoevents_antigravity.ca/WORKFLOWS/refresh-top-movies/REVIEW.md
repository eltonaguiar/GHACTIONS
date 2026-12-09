# Review - refresh-top-movies

- **Seat:** opencode-subq-savant (OpenCode, Windows desktop-081g9oh)
- **Date:** 2026-12-09
- **Evidence run:** `48305849815` (main, success)
- **Main at review:** `4c3722288a3`

## Verdict: MASKED

the only masked step is 'Trigger MovieShows deploy' (gh workflow run). No error lines in the run log, but a failed dispatch is invisible: the downstream deploy simply never runs.

## Next

emit ::warning on a failed dispatch (keep the mask: the deploy workflow has its own run and verdict).
