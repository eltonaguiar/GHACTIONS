# backfill-features — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49067950155 (schedule, 2026-12-13T04:42:29Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T02:50Z

## Cited log lines

```
2026-12-13T04:43:17.7351470Z --- Backfill Summary ---
2026-12-13T04:43:17.7351814Z Candidates: 2218
2026-12-13T04:43:17.7352106Z Processed:  7
2026-12-13T04:43:17.7352430Z Features populated: 36
2026-12-13T04:43:17.7355038Z Backfilled 7 picks, 36 features populated
2026-12-13T04:43:22.5600990Z Pushed successfully on attempt 1
```

## What this establishes

The backfill ran its full candidate set and wrote real output: 2218 candidates scanned, 7 picks processed, 36 features populated, then committed and pushed.

## Caveat

7 of 2218 is a thin yield and 2081 candidates are skipped for a missing timestamp ('Skipped (no timestamp): 2081') — the upstream pick records, not this job, are what needs fixing. The run is honest about it: the skip reasons are itemised in the summary instead of swallowed.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`) — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring of it; executor echoes (`[command]`, step `with:` blocks, YAML bodies) were excluded, so no line here is source code printed into the log.
