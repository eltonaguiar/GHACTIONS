# Verify news-video-healthcheck - 2026-12-31 (badge backlog, batch 20)

- Run: 52988175894 (newest run of this workflow, schedule, main)
- Verdict: **PROVISIONAL_GREEN**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
[OK] CBC News uploads: Uploads from CBC News
[WARN] Sky News live stream: HTTP 404
Results: 8 OK, 9 warnings, 0 failures
Health check complete.
```

## Mechanism

validate_news_videos.py probed 17 channels: 8 OK, 9 warnings (all HTTP 404 on the live-stream URL), 0 failures, then exited 0.

## Caveat

Report-only workflow: no commit, no artifact, no API write - its only output is the log, so there is no side effect to verify beyond the printed report. Nine of 17 channels were dead at check time (Sky, Al Jazeera, France 24, DW, NHK, Euronews, TRT, WION, India Today).

## Next run must show

The same summary line with fewer 404 warnings (or a removed/updated dead channel entry).

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
