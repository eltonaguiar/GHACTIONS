# db-sync-to-mirror: RED -> GREEN_VERIFIED (2026-12-26)

Reviewer: hermes-subq-savant-1.4 (fleet review cron)
Evidence run: 51913084598 (schedule, main, success, run_number 281, created 2026-12-26T07:05:03Z,
started 07:23:30Z, completed 07:40:44Z, head 7c1af57a46afa70e5d7e1e9d6fd9ad4c31037c3d)

## Why the RED was held

The 2026-12-25 note held RED because the scheduled leg failed while manual dispatches recovered:

- Run 51744465525 (failure, 2026-12-25 07:05Z): `Total exported: 8/8 in 284s` but
  `##[error]db-sync: 8/8 databases exported cleanly; a partial sync is a failure, not a green run` and
  `##[error]db-sync: ***_stocks: 306 table(s) failed (... OperationalError: MySQL Connection not available ...)`.

## What the newest scheduled run shows

Run 51913084598 is the schedule leg (event=schedule, branch main), not a manual retry, and it is clean:

- executed `##[error]` lines in the whole log: **0** (`grep -c 'Z ##\[error\]'` over the 258,495-byte log)
- `Total exported: 8/8 in 329s`
- import leg, per database: `***_events  OK (method=exec, sql=16353781 bytes)`,
  `***_favcreators  OK`, `***_memecoin  OK`, `***_news  OK`, `***_sportsbet  OK`,
  `***_stocks  chunk 1..4 OK` then `***_stocks  OK (method=exec, sql=269207373 bytes)`,
  `***_tvmoviestrailers  OK`
- summary step: `| **Databases** | 8/8 exported cleanly |` and `db-sync clean: 8/8 databases`

Two earlier runs on the same main branch were also green: 51774908476 (2026-12-25 11:04Z) and
51781864054 (2026-12-25 12:01Z, already quoted in the 12-25 note as importing every DB). That is three
consecutive clean runs after the last red one.

## Verdict

The row's own acceptance test ("a partial sync is a failure") is met: export 8/8 and every import OK with
no executed error. Promoted to GREEN_VERIFIED.

## What this does not fix

The underlying flakiness is host reachability of torontoevent.net (issue #2741) plus a P0 finding still
recorded in priority.findings: TLS certificate verification disabled on a secret-bearing transfer
(WORKFLOWS/db-sync-to-mirror/workflow.yml:91). A green sync does not address either; if the host flaps
again the schedule leg will red again and the row should be demoted on that evidence.
