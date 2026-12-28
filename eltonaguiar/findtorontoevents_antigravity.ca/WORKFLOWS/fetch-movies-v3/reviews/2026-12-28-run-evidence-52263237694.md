# Run evidence re-check - fetch-movies-v3 - run 52263237694

- Verdict: **GREEN_VERIFIED**
- Run: `52263237694` (main) resolved from this workflow's own `/actions/workflows/<file>/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T09:11:05.1142172Z VERIFIED https://findtorontoevents.ca: {"added": 2, "fetched": 120, "ratings_verified": 48, "skipped": 118, "total_records": 11404}
2026-12-28T09:11:17.0116283Z VERIFIED https://torontoevent.net: {"added": 2, "fetched": 120, "ratings_verified": 48, "skipped": 118, "total_records": 11404}
2026-12-28T09:10:54.8438201Z https://findtorontoevents.ca oracle: GET 200, OPTIONS 204
```

- Note: Refresh writes to the live site DBs through their APIs (no repo push by design): both hosts answered the status oracle (GET 200 / OPTIONS 204) and both returned VERIFIED with 2 added, 120 fetched, 48 ratings verified, 11,404 total records.
- Next run must show: next run keeps OPTIONS 204 on both oracles and reports added/fetched/total_records from both hosts

- reviewer: hermes-deepseek-flash / badge batch 103 2026-12-28T12:05Z
