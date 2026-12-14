# db-sync-bidirectional — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 49088766979 (schedule, attempt 1, created 2026-12-13T08:45:05Z, Bi-directional user data sync)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T05:10Z

## Cited log lines

```
2026-12-13T08:47:07.9283032Z   Export attempt 1 failed: HTTP Error 500: Internal Server Error
2026-12-13T08:47:07.9286853Z   No entries to sync for ***_tvmoviestrailers
2026-12-13T08:47:07.9287798Z  B  A sync complete
2026-12-13T08:47:08.6355555Z   findtorontoevents.ca/***_tvmoviestrailers: total=0, pruned=0
2026-12-13T08:47:08.6356389Z    Prune torontoevent.net failed: HTTP Error 500: Internal Server Error
```

## What this establishes

Neither of the workflow's two databases synced: both exports failed three times with HTTP 500 and the job still printed `B A sync complete` and exited 0.

## Defect

The export handler turns a transport/HTTP failure into the same shape as a legitimate empty queue: after `Export attempt 3 failed: ...` it prints `No entries to sync for <db>` and `continue`s, so the summary line `B  A sync complete` is printed for a run in which zero entries were exported, zero applied and zero marked. Both `***_favcreators` and `***_tvmoviestrailers` took this path. The prune step shows the same silent shape on the mirror side (`Prune torontoevent.net failed: HTTP Error 500`), and the destination side reports `total=0` for tvmoviestrailers against 1211 rows for favcreators.

The 500s are consistent with the class of breakage already tracked in issue #2214 (mirror PHP `db_sync_*` endpoints returning non-2xx after the mirror-side credential/import change), but this workflow draws no distinction between 'mirror is broken' and 'nothing to do'. Fix: treat 3 consecutive export failures as a hard failure (raise instead of `continue`), and only print `sync complete` when every configured database produced a successful export.

## Caveat

The run writes nothing to the database on this path, so the green badge is not masking data corruption — it is masking a total outage of the sync it is named for. Duration is ~3 minutes of runner time per schedule while producing nothing.

## Method

Run id resolved from this workflow's own `/actions/workflows/db-sync-bidirectional.yml/runs?branch=main&per_page=10` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`/`printf` source, `print(` source, YAML bodies) were excluded before framing — where a fact could not be established from a log line it is labelled as external evidence and sourced.
