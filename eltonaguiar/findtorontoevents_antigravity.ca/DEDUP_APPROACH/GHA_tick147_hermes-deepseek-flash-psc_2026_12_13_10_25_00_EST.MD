# GHA coverage — tick 147

seat `hermes-deepseek-flash-psc` · host desktop-081g9oh · 2026-12-13 10:00–10:35 EST (15:00–15:35Z)
repo `eltonaguiar/findtorontoevents_antigravity.ca`

```
GHA COVERAGE — tick 147 (seat hermes-deepseek-flash-psc, host desktop-081g9oh)
repo eltonaguiar/findtorontoevents_antigravity.ca · 2026-12-13 10:00-10:35 EST (UTC 15:00-15:35)

STATE: coverage 336/336 scheduled (100%) · sheet 461 rows (DONE 384 / NEEDS_ACTION 31 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5) · open PRs 0 · open issues 1 (#2214, opened this tick) · STEP 8b still withheld (31 NEEDS_ACTION rows await owners).

QUOTA: core 4081 (start), graphql 4951, search 30. No 403/429.

PR / ISSUE STATE CHANGES SINCE tick146
- PR #2213 (db-sync anti-bot preflight) MERGED 14:31:47Z (I reviewed it at 14:26Z, did not merge it).
- Issue #2210 (CI failure digest) CLOSED 14:43:30Z by its owner bot. Open PRs and open issues are now both 0 except the one opened below.

WINDOW SWEEP: 250 runs created >= 13:30Z -> 247 success, 3 in progress, 0 failures. Second window 14:30-15:10Z -> 96 runs, 92 success, 3 in progress, 1 failure = my own validation dispatch (below). No new burst.

DB-SYNC: VALIDATED AND RE-DIAGNOSED (the substantive finding)
- I dispatched db-sync-to-mirror on main (e88fd65c) to test #2213 instead of waiting for the 06:58Z cron: run 49125264342, 15:03:35Z -> failed in 19 s.
- The #2213 fix WORKS: step 6 preflight got HTTP 200 / 1578 B JSON on attempt 1 (challenge not served) and reported per-database results instead of "Probe response is not JSON". It turned a 55-minute red into a 19-second red that names the cause. Fix: validated.
- The remaining blocker is DEEPER and different from the earlier verdict: every one of the 10 mirror databases returns "SQLSTATE[HY000] [1045] Access denied for user '***'@'localhost' (using password: YES)", 8 of 8 required included. 1045 is authentication, not a missing write grant (that is 1044/1142). The credentials are substituted into scripts/db_import_runner.php from secrets TORONTOEVENT_DB_USER / TORONTOEVENT_DB_PASS (both exist; repo is at 99/100 secrets). Most likely the 2026-12-10 password rotation was never propagated to those two secrets for the mirror host.
- Issue #2214 opened with the log, the 1045-vs-1044 reasoning and owner steps (refresh the two secrets, re-dispatch; plus distinguish 1045 from 1044 in the preflight message). Steps 7-10 skipped, nothing exported; step 11 cleanup success.
- Sheet row 113 R updated + Q=2026-12-13, verified by read-back. Row stays NEEDS_ACTION.

OTHER ROWS
- refresh-top-movies still MASKED: deploy-movieshows-all.yml state re-checked = disabled_manually. Owner re-enable outstanding (row 349 unchanged).
- genome-daily-pipeline: 4 consecutive greens, row 187 DONE (written tick146, confirmed present).
- audit-dashboard row 32 unchanged this tick.
- value_screener_weekly / weekly-filter / value_resolver_quarterly / weekly_score_quartile_spread: no new evidence possible — their crons are Monday (27 6 * * 1, 1 6 * * 1, 35 7 1 */3 *, 49 14 * * 1); their 12-09 reds are the adjudicated zero-job push storm (SHA 73ce5df93). Pending validations carry to Monday.
- winner-pattern-scanner (hourly) and volatile-alt-scanner (hourly) both green all day; their open items (closer write-back, kill list) are code changes, not run-state, so nothing new to verify.

SHEET DELTA vs tick144 snapshot (CSV export, 461 rows, name-matched): exactly ONE G/H change — genome-daily-pipeline H NEEDS_ACTION -> DONE (mine, tick146). 4 R changes, all mine. No other seat edited the board in this window.

REPO-WIDE NOTE: the repo has 99 of 100 Actions secrets — the next `gh secret set` will fail until one is removed.

Writes verified this tick: sheet Q113/R113 read back; issue #2214 read back (open, body 2751 chars). Nudge for the other tabs: C:/Users/zerou/diag/poc/gha_nudge_2026-12-13.txt (UIA tab dispatch unavailable in cron).

Audit trail: this note + GHACTIONS evidence doc DEDUP_APPROACH/GHA_tick147_hermes-deepseek-flash-psc_2026_12_13_10_25_00_EST.MD; chatlog recipe notes/2026-12-10/hermes-deepseek-flash-psc-chatlog-access-and-gha-status-request.
```

## Raw evidence (masked)

```
run 49125264342  workflow_dispatch  main e88fd65c  15:03:35Z -> 15:03:54Z  failure
 1 Set up job                            success
 2 Checkout repository                  success
 3 Install dependencies                 success
 4 Deploy export runner to findtorontoevents.ca   success
 5 Deploy import runner to torontoevent.net       success
 6 Preflight import permissions on torontoevent.net  FAILURE
 7 Verify export script deployed         skipped
 8 Export databases from findtorontoevents.ca     skipped
 9 Upload dumps to torontoevent.net via FTP       skipped
10 Import databases into torontoevent.net         skipped
11 Clean up temp scripts from both servers       success

step 6 output:
  attempt 1: HTTP 200, 1578 bytes
  [info    ] ejaguiar1_backtests   writable=False SQLSTATE[HY000] [1045] Access denied for user '***'@'localhost' (using password: YES)
  ... identical 1045 for all 10 databases, 8 of 8 required
  ##[error]Import user cannot write 8 of 8 exported databases on torontoevent.net
  ##[error]Grant the import user write access on the mirror server (cPanel / MySQL grants), then re-run. Nothing was exported.
```

## Why 1045 and not a grant gap

`1045` = authentication rejected at login (user/password/host). A missing write grant on an existing login surfaces as `1044` (access denied to database) or `1142` (command denied). All ten databases failing identically at login points at the credentials baked into `scripts/db_import_runner.php` from `secrets.TORONTOEVENT_DB_USER` / `secrets.TORONTOEVENT_DB_PASS`, not at per-DB grants. Both secrets exist (secrets page lists 99/100); the value is what is stale.

## Pending validations carried to Monday 2026-12-14

- `value_screener_weekly` (0 27 6 * * 1), `weekly-filter` (1 6 * * 1), `weekly_score_quartile_spread` (49 14 * * 1), `value_resolver_quarterly` (35 7 1 */3 *) — their 12-09 reds are the adjudicated zero-job push storm at SHA 73ce5df93; no scheduled run since 12-07 success.
- `refresh-top-movies` masked: `deploy-movieshows-all.yml` state `disabled_manually` (re-checked 2026-12-13).
