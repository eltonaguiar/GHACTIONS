# db-credentials-test — PROVISIONAL_GREEN

**Verdict: PROVISIONAL_GREEN**

**Run:** 45758301886 (schedule, attempt 1, created 2026-11-26T04:56:00Z, DB Credentials Test)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T05:10Z

## Cited log lines

```
2026-11-26T04:56:53.2371009Z DATABASE                     RESULT   DETAIL
2026-11-26T04:56:53.2376111Z ejaguiar1_stocks             OK       464 tables  (0.4s)
2026-11-26T04:56:53.2377769Z 10/10 databases authenticated from GitHub Actions
```

## What this establishes

On 2026-11-26 every one of the 10 databases authenticated from a GitHub-hosted runner (runner egress IP 20.169.76.177, host mysql.50webs.com), with real table counts per database (backups 414, stocks 464, memecoin 58, favcreators 59, sportsbet 49, tvmoviestrailers 15, events 5, news 2, backtests 10, deals 0).

## Caveat

This cannot be promoted to GREEN_VERIFIED: the workflow is `workflow_dispatch`-only (0 scheduled runs, 4 total) and its newest run is 2026-11-26T04:56Z — 18 days before this review. A green badge on a manual-only test asserts the state of the world on the day someone last pressed the button. Nothing here covers the credential class that issue #2214 tracks (the mirror import user failing 1045 as runner IPs rotate); this test's own note `this IP must be in the 50webs Remote-MySQL allowlist` is precisely the failure mode that cannot be detected by a test nobody schedules.

## Method

Run id resolved from this workflow's own `/actions/workflows/db-credentials-test.yml/runs?branch=main&per_page=10` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`/`printf` source, `print(` source, YAML bodies) were excluded before framing — where a fact could not be established from a log line it is labelled as external evidence and sourced.
