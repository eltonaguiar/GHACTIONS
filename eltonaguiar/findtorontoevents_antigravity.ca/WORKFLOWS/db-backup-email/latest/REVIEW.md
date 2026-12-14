# db-backup-email — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 49214630064 (schedule, attempt 1, created 2026-12-14T04:46:26Z, FINDTORONTOEVENTS.CA Database Backups)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T05:10Z

## Cited log lines

```
2026-12-14T04:48:32.1625114Z      ***_deals.sql.gz (0.3 KB)
2026-12-14T04:48:32.1635009Z    Skipping ***_stocks after 3 failures
2026-12-14T04:48:32.1636539Z  6 databases exported
2026-12-14T04:48:32.4327293Z  Combined archive: 8.2M	/tmp/findtorontoevents_db_backup_2026-12-14.tar.gz
```

## What this establishes

Of the 8 databases the job declares (`DATABASES: ***_deals ***_events ***_favcreators ***_memecoin ***_news ***_sportsbet ***_stocks ***_tvmoviestrailers`), only 6 exported. `***_favcreators` and `***_stocks` each failed 3 attempts with `Expecting value: line 1 column 1 (char 0)` — a non-JSON body, i.e. a PHP error page rather than a dump — and the run is green: the 6 remaining dumps were tarred, uploaded as artifact 16717863479 (8,548,324 bytes) and the step summary reads `Database Backup Complete`.

## Defect

Two defects, both silent:

1. **Partial backup is indistinguishable from a complete one.** The only guard is `if total == 0: raise RuntimeError("No databases exported successfully")`, so losing any number of databases short of all of them exits 0, and the Summary step prints `Database Backup Complete` plus a `Recipients` row for a backup that is missing 2 of 8 databases — including `stocks`, the 464-table primary.
2. **`***_deals.sql.gz` is 297 bytes** and is counted in the same `6 databases exported` total as the 3.1 MB `events` dump: an empty schema-only dump passes as a backup.

This is not a one-off. The two prior scheduled runs show the identical pattern, same two databases, same 6-database total:
  - run 49067878016 (2026-12-13): `Skipping ***_favcreators after 3 failures` / `Skipping ***_stocks after 3 failures` / `6 databases exported`
  - run 48932091728 (2026-12-12): `Skipping ***_favcreators after 3 failures` / `Skipping ***_stocks after 3 failures` / `6 databases exported`

So at least three consecutive daily backups are green with `favcreators` and `stocks` unbacked. Fix: fail when `total < len(databases)` (or assert a per-DB expected set), and fail on dumps below a minimum size.

## Caveat

There is no email step in this run and none can fire: the `Send backup email` step was deliberately deleted on 2026-12-08, with the reason recorded in the workflow file itself (50webs SMTP `550 relay not permitted`, INCIDENT_OVERALL #36, and `if: false` is an actionlint error). So the summary's `Recipients` row is cosmetic, and nobody is notified of a partial backup by design — which is exactly why the exit code has to carry it.

## Method

Run id resolved from this workflow's own `/actions/workflows/db-backup-email.yml/runs?branch=main&per_page=10` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`/`printf` source, `print(` source, YAML bodies) were excluded before framing — where a fact could not be established from a log line it is labelled as external evidence and sourced.
