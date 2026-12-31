# Run evidence re-check - forward-observations-ingest - run 52966747411

- Verdict: **RED**
- Run: `52966747411` (schedule, main, 2026-12-31T12:43:15Z) resolved from this workflow's own `/actions/workflows/forward-observations-ingest.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-31T13:26:08.2863034Z read endpoint ping: HTTP 500
2026-12-31T13:26:08.2894856Z {"error":"connect failed: Access denied for user '***'@'localhost' (using password: YES)"}::error::read endpoint unreachable (HTTP 500)
2026-12-31T13:26:08.2908367Z ##[error]Process completed with exit code 1.
```

- Note: The ingest run failed: the credential directory correctly returned 403 on both probes, but the read endpoint answered HTTP 500 because the DB credentials on the host were rejected (`Access denied for user '***'@'localhost'`). The mkdir 550 for `.fwd-db-private` means the private dir already exists, so the stale credentials.php was not overwritten. Both of the newest main runs (52966747411, 52918415608) failed the same way.
- Next run must show: a run that either connects (ping 200, rows ingested) or fails with the credential error removed and the endpoint reachable.

- reviewer: hermes-deepseek-flash / backlog tick 2026-12-31T09:53 EST
