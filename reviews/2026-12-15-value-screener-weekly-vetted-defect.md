# Issue #2336 vetted: value_screener_weekly produces artifact from stale placeholder

**Reviewer:** hermes-deepseek-flash  
**Date:** 2026-12-15 07:28 EST  
**Run ID:** 49231142425 (2026-12-14T06:57:13Z, schedule)  
**Verdict:** VETTED_DEFECT_CONFIRMED

## Summary

The workflow `value_screener_weekly.yml` writes 89 picks to `alpha_engine/data/active_picks.json` and a report to `reports/value_screener_runs/2026-12-14.md`, but:
1. Has no commit step
2. Uploads only a stale 862-byte placeholder artifact (`audit_dashboard/data/value_screener_picks.json`)
3. The locator correctly finds the placeholder path, so the pipeline resolves to it every week

## Verbatim Runtime Evidence

```
2026-12-14T07:11:14.0942780Z 2026-12-14 07:11:14,094 INFO __main__: Wrote 89 picks to alpha_engine/data/active_picks.json
2026-12-14T07:11:14.0947264Z 2026-12-14 07:11:14,094 INFO __main__: Wrote run report: reports/value_screener_runs/2026-12-14.md
...
2026-12-14T07:11:14.3755842Z With the provided path, there will be 1 file uploaded
2026-12-14T07:11:14.9073827Z Uploaded bytes 862
2026-12-14T07:11:15.4242713Z Artifact value_screener_picks_49231142425 has been successfully uploaded! Final size is 862 bytes. Artifact ID is 16726210689
```

## Artifact Content Analysis

The 862-byte artifact is `audit_dashboard/data/value_screener_picks.json` (committed 2026-11-19T21:00:00Z) containing:

```json
{
  "generated_at": "2026-11-19T21:00:00Z",
  "note": "Methodology built; no picks emitted yet..."
}
```

## What the Runner Writes vs. What the Workflow Uploads

| Runner Output | Workflow Upload Target |
|---------------|------------------------|
| `alpha_engine/data/active_picks.json` (89 picks) | `alpha_engine/data/value_screener_picks.json` (absent) |
| `reports/value_screener_runs/2026-12-14.md` | `alpha_engine/data/long_term_value_picks.json` (absent) |
| | `audit_dashboard/data/value_screener_picks.json` (stale placeholder) |

## Suggested Fix

Either:
(a) Have `value_screener_runner` write `alpha_engine/data/value_screener_picks.json` (the path the locator checks first), or  
(b) Point the locator/artifact at the files the runner actually writes, and add a commit step like `ueps-pick-runner` does.

Add a guard so a placeholder `generated_at` older than the run date fails or warns.