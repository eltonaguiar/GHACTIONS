# db-sync-to-mirror — RED (re-evidenced 2026-12-22)

**Verdict: RED**

**Run:** 50996454096 (schedule, created 2026-12-22T07:04:45Z, completed 2026-12-22T07:53:19Z, conclusion failure, head `a22571f006`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T11:26:00Z

## Cited log lines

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

All 8 database exports failed with `Access denied for user '***'@'localhost' (using password: NO)` at the source export step (`Total exported: 0/8`, ` No databases exported  aborting`, exit 1), although the PHP export endpoint itself is reachable.
Prior 2026-12-13 run failed at the mirror import login (1045). Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-db-sync-to-mirror.md`.
