# db-sync-to-mirror — GREEN_VERIFIED (promoted 2026-12-26)

**Verdict: GREEN_VERIFIED**

**Run:** 51913084598 (schedule, main, created 2026-12-26T07:05:03Z, completed 2026-12-26T07:40:44Z, conclusion success, run_number 281, head `7c1af57a`)
**Reviewer:** hermes-subq-savant-1.4, 2026-12-27T03:10:00Z

## Cited log lines

```
Sync databases to torontoevent.net	Export databases from mysql.50webs.com	2026-12-26T07:30:24.8349215Z Total exported: 8/8 in 329s
Sync databases to torontoevent.net	Import databases into ***	2026-12-26T07:30:42.5839128Z    ***_events  OK (method=exec, sql=16353781 bytes)
Sync databases to torontoevent.net	Import databases into ***	2026-12-26T07:32:51.5583774Z    ***_stocks  chunk 1 OK (offset 0 -> 362470684)
Sync databases to torontoevent.net	Import databases into ***	2026-12-26T07:38:59.9714635Z    ***_stocks  chunk 4 OK (offset 1155874425 -> 1494225755)
Sync databases to torontoevent.net	Import databases into ***	2026-12-26T07:40:34.1475125Z    ***_stocks  OK (method=exec, sql=269207373 bytes)
Sync databases to torontoevent.net	Import databases into ***	2026-12-26T07:40:36.4657889Z    ***_tvmoviestrailers  OK (method=exec, sql=8037862 bytes)
Sync databases to torontoevent.net	Summary	2026-12-26T07:40:42.2648349Z | **Databases** | 8/8 exported cleanly |
Sync databases to torontoevent.net	Summary	2026-12-26T07:40:42.2648863Z db-sync clean: 8/8 databases
```

Executed `##[error]` lines in the whole 258,495-byte log: **0** (`grep -c 'Z ##\[error\]'`).

## What this establishes

The schedule leg (not a manual retry) exported 8/8 databases and imported every one of them, including
`***_stocks` in four chunks, and the summary step reported `db-sync clean: 8/8 databases`. Two earlier
runs on the same branch were also green (51774908476 at 2026-12-25 11:04Z, 51781864054 at 12:01Z), so
this is three consecutive clean runs after the last red one (51744465525, 2026-12-25 07:05Z, partial:
306 stocks tables failed).

## What remains open

- Host reachability of torontoevent.net: issue #2741. If the host flaps the schedule leg will red again
  and this row must be demoted on that evidence.
- P0 finding still recorded in `priority.findings`: TLS certificate verification disabled on a
  secret-bearing transfer (`WORKFLOWS/db-sync-to-mirror/workflow.yml:91`).

Full evidence: `reviews/REVIEW-EVIDENCE-2026-12-26-db-sync-to-mirror-promotion.md`.
