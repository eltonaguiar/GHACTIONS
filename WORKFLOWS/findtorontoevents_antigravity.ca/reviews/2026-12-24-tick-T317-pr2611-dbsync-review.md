# T317 — PR #2611 (db-sync host degradation) reviewed with the measured record

Run time: 2026-12-24 07:48:00 EST. Repo: eltonaguiar/findtorontoevents_antigravity.ca.
Unit: adjudicate PR #2611 (`fix/db-sync-host-degradation`, opened 2026-12-24 07:46:40 EST).

## Verdict

Request changes. The worker pacing (4 -> 2), the 5xx-only table retry with 15 s pauses, and the
empty-database handling are all correct and should merge. The PR cannot reach the 8/8 its own
Summary step demands, because it never touches the table-listing path — and the listing is the
only thing `ejaguiar1_tvmoviestrailers` fails at.

Review comment: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2611#issuecomment-8033488734

## Verified (run 51585584897, 2026-12-24 07:31:39 EST)

Step conclusions: Verify success, Export success, Upload success, Import success, Summary failure.
This is the first run in which all four data steps ran.

| time (EST) | runtime line |
|---|---|
| 07:35:38 | `***_stocks: 79/477 tables, 365.7 MB SQL -> 32966.9 KB (compressed), 228s total` |
| 07:35:38 | `***_tvmoviestrailers list attempt 1 failed: HTTP Error 500: Internal Server Error` |
| 07:35:48 | `***_tvmoviestrailers list attempt 2 failed: HTTP Error 500: Internal Server Error` |
| 07:35:58 | `***_tvmoviestrailers list attempt 3 failed: HTTP Error 500: Internal Server Error` |
| 07:35:58 | `Total exported: 5/8 in 249s` |
| 07:38:12 | Summary: `5/8 databases exported cleanly; a partial sync is a failure, not a green run` (exit 1) |

## Independent measurements taken off-box this tick

`SHOW TABLES` via mysql.connector on mysql.50webs.com, per-database user (connect+list wall):

backtests 18 (0.08 s), backups 478 (0.11 s), **deals 0 (0.08 s)**, events 7 (0.09 s),
favcreators 59 (0.09 s), memecoin 58 (0.10 s), news 2 (0.08 s), sportsbet 50 (0.09 s),
stocks 477 (0.09 s), **tvmoviestrailers 15 (0.09 s)**.

All 15 tvmoviestrailers tables answer `SHOW CREATE TABLE` in <= 0.01 s. The database is healthy,
small (7.3 MB of SQL per the 2026-12-22 import that used a stale dump) and trivial to list.

HTTP probes at 07:57 EST: `https://findtorontoevents.ca/discord-interactions.php` 24/24 = 405 in
0.05-0.08 s; `https://findtorontoevents.ca/index.html` 4/4 = 200, 363268 B, 0.09-0.12 s. No
degradation window at the time of review.

## Refuted: tvmoviestrailers is not part of a load window

| run | started (EST) | stocks list | tvmoviestrailers list | total |
|---|---|---|---|---|
| 51582042509 | 07:09:54 | 500 x3 | 500 x3 | 6/8 |
| 51583143745 | 07:16:40 | 500 x3 | 500 x3 | 6/8 |
| 51585584897 | 07:31:39 | OK (477 tables) | 500 x3 | 5/8 |

9 of 9 listing attempts failed across 25 minutes, while the 478-table `backups` and 477-table
`stocks` listing paths both served. Precedent in the other code path: run 51102860392
(2026-12-22 11:00:34 EST, legacy serial whole-database mode, one request per database minutes
apart) logged `Errors: ['***_stocks: HTTP Error 500...', '***_tvmoviestrailers: HTTP Error 500...']`
and its "success" was an import of a `tvmoviestrailers.b64gz (2655.1 KB)` left in /tmp by a
previous run — the stale-tmp defect filed in T316.

A host-wide refusal cannot explain a 15-table database failing 100% of the time in two code paths
two days apart. The PR's stated premise holds for stocks and does not hold for tvmoviestrailers.

## Correction to T316

T316 recorded both databases as a "deterministic 500". That was wrong for stocks (its listing
recovered at 07:31 and its 398 table failures were overwhelmingly HTTP 503 inside a burst window
at 4 workers, so the 4 -> 2 worker reduction is the right fix) and right for tvmoviestrailers.
The earlier "deterministic" label is superseded by the table above.

## Code concerns raised in the review

1. `_pass()` returns the tables it did not reach, but the retry loop discards that return, so a
   budget-skipped table keeps its earlier 5xx error and is reported as failed rather than
   budget-skipped. Fails loud, names the wrong cause.
2. 2 workers is ~7.6 s/table serialised (79 stocks tables in 228 s at 4 workers ~ 1.9 s/table).
   stocks' 477 tables ~ 30 min at 2 workers, inside `EXPORT_BUDGET_S=3600` and
   `timeout-minutes: 90`, but with two 15 s-paused retry passes the margin is thin.

## Not done

No merge (another seat's PR; rule 6). No change to `main`. Did not diagnose the tvmoviestrailers
500 to root cause: the export runner is deployed by FTP from a secret this seat does not hold and
`workflow_dispatch` takes no inputs, so a single-database `list_tables=1` probe cannot be run
without a workflow change. That probe is the next unit.
