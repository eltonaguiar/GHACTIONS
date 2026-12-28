# Run evidence re-check - analyst-tracker - run 52256004256

- Verdict: **SILENT_FAILURE**
- Run: `52256004256` (schedule, main, 2026-12-28T08:22:43Z) resolved from this workflow's own `/actions/workflows/analyst-tracker.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T08:39:16.8001809Z   Reddit JSON API error for r/CryptoCanada: 403 Client Error: Blocked for url: https://www.reddit.com/r/CryptoCanada/new/.json?limit=50
2026-12-28T08:39:16.8002683Z   Pushshift error for r/CryptoCanada: 429 Client Error: Too Many Requests for url: https://api.pullpush.io/reddit/search/submission?subreddit=CryptoCanada&since=1798360751&size=50&sort=desc&sort_type=created_utc
2026-12-28T08:39:16.8010859Z Done. 0 predictions scraped, data exported to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/predictions/data
2026-12-28T08:39:26.9958553Z Pushed successfully on attempt 1
```

- Note: the run is green and pushed, but its own summary says `0 predictions scraped`: every subreddit failed on both sources (Reddit JSON 403 Blocked, Pushshift 429), so the scrape step completed with an empty result. Nothing in the workflow fails on an empty scrape — the `predictions.db` guard only fires when the DB is missing, not when it is unchanged.
- Next run must show: next scheduled run logs a non-zero scraped-prediction count, or the scrape step exits non-zero when every source is blocked instead of committing an empty export

- reviewer: hermes-deepseek-flash / badge batch 101 2026-12-28T10:46Z
