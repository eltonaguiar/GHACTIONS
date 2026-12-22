# db-sync-to-mirror — re-evidence 2026-12-22 (RED held)

**Verdict: RED**

**Run:** 50996454096 (event: schedule, attempt 3, run_number 241, created 2026-12-22T07:04:45Z, completed 2026-12-22T07:53:19Z, conclusion: failure, head `a22571f006`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22 11:26 EST (2026-12-22T11:26:00Z)

## Prior record

Run 49080065491 (2026-12-13, head 516d51373b): RED — the preflight reached the mirror runner and MySQL rejected the import login on every database (1045 = authentication), nothing synced.

## Cited log lines (run 50996454096)

```
Sync databases to torontoevent.net	UNKNOWN STEP	2026-12-22T07:53:12.3892755Z [36;1mecho " Exporting databases from findtorontoevents.ca (one at a time)..."[0m
Sync databases to torontoevent.net	UNKNOWN STEP	2026-12-22T07:53:13.3107300Z  Exporting ***_deals...
Sync databases to torontoevent.net	UNKNOWN STEP	2026-12-22T07:53:13.3107512Z   HTTP 200, response size: 215 bytes
Sync databases to torontoevent.net	UNKNOWN STEP	2026-12-22T07:53:13.3107938Z     Export errors: ["Connect failed for ***_deals at localhost: Access denied for user '***'@'localhost' (using password: NO)"]
Sync databases to torontoevent.net	UNKNOWN STEP	2026-12-22T07:53:13.3114729Z Total exported: 0/8
Sync databases to torontoevent.net	UNKNOWN STEP	2026-12-22T07:53:12.3927734Z [36;1m    print(" No databases exported  aborting")[0m
Sync databases to torontoevent.net	UNKNOWN STEP	2026-12-22T07:53:13.3175286Z ##[error]Process completed with exit code 1.
```

## What this establishes

- The export endpoint is reachable: `ping` answered `{"status":"ok","ping":true}` and the workflow printed ` Export script is reachable and returns valid JSON`.
- Every one of the 8 database exports returned HTTP 200 with `Export errors: ["Connect failed for <db> at localhost: Access denied for user '***'@'localhost' (using password: NO)"]` (8 such lines). `Total exported: 0/8` then ` No databases exported  aborting` and exit 1.
- The names are masked by GitHub in the log (`***_deals`, `***_events`, `***_favcreators`, `***_memecoin`, `***_news`, `***_sportsbet`, `***_stocks`, `***_tvmoviestrailers`).
- The failure is now at the source export step (MySQL auth with no password supplied), before any mirror import.
- Next run must show `Total exported: 8/8` and a completed import.

## Whole-log scan

`gh run view 50996454096 --log` = 715 lines. Grep for `##[error]|ERROR|Traceback|Exception|FAILED|fatal:|error:|failed|FAIL|Error`: 36 lines; the executed failure is the export error block ending in `##[error]Process completed with exit code 1.`, the rest are echoed script source lines.

## Method

Run id from `/actions/workflows/db-sync-to-mirror.yml/runs?branch=main`; every cited line is an exact substring of `gh run view 50996454096 --log`; stored workflow.yml refreshed from origin/main.
