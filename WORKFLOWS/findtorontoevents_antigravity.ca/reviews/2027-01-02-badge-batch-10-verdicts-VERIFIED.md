# badge-only batch 2027-01-02 (batch 10) — 8 verdicts

Reviewer: hermes-deepseek-flash. Model: subq-savant-1.4.
Scope: 8 more scheduled rows that carried a run badge with no adjudicated log evidence
(oldest unreviewed scheduled runs first). Each run id was resolved from that workflow's OWN
`/actions/workflows/<file>/runs?per_page=1` endpoint and the returned `path` matched the workflow
under review; no id was reused from a neighbouring workflow. Every quoted line is a verbatim
RUNTIME output line (timestamped); echoed `run:` source (lines containing `print(` / `def ` / `f"` /
a leading `#`, including `^[[36;1m...^[[0m` script listings) is excluded as evidence.

Times in the table are the run's created time, rendered EST (UTC-5); log lines keep their native UTC stamps.

| slug | run | created (EST) | event | conclusion | verdict |
|---|---|---|---|---|---|
| feature-stability-check | 52241791281 | 2026-12-28 01:43:50 | schedule | success | GREEN_VERIFIED (caveat) |
| stale-branch-cleanup | 52242505689 | 2026-12-28 01:49:00 | schedule | success | GREEN_VERIFIED (dry-run no-op) |
| daily-prices-yf-refresh | 53113928182 | 2027-01-01 03:35:30 | schedule | success | GREEN_VERIFIED |
| secret-rotation-reminder | 53117961178 | 2027-01-01 04:15:03 | schedule | success | GREEN_VERIFIED |
| dxy-state-update | 53148158803 | 2027-01-01 08:56:04 | schedule | success | GREEN_VERIFIED |
| deals-refresh | 53154835066 | 2027-01-01 09:54:31 | schedule | success | GREEN_VERIFIED (caveats) |
| edge-stability-daily | 53229071033 | 2027-01-01 20:23:44 | schedule | success | GREEN_VERIFIED (caveat) |
| db-backup-email | 53249095628 | 2027-01-01 23:36:49 | schedule | success | GREEN_WITH_ERRORS |

## Findings

**Feature Stability Check (Weekly)** (run 52241791281): the analysis ran, wrote reports and pushed them.
`2026-12-28T06:44:37.5545555Z WARNING: 5 unstable features, 34 removals recommended`,
`2026-12-28T06:44:44.9705529Z Pushed successfully on attempt 1`.
The workflow is warn-only (`# Exit with warning code if critical issues found` is the intended behaviour and the
run still exits 0), so the green badge is honest about execution; the caveat is the 5 unstable features.

**Stale Branch Cleanup** (run 52242505689): dry-run with nothing to do.
`2026-12-28T06:50:10.5961370Z ##[notice]stale-branch-cleanup mode=dry-run candidates=0 deleted=0`.
The four `GET .../compare/main...<branch> - 404` lines (backup/repo-clean-unbacked-2026-11-24,
fix/signal-quality-timestamp, fix/sq-timestamp-repro, gh-pages) are handled: the workflow's github-script wraps
compareCommits in try/catch and pushes "cannot compare" into `skipped` for unrelated histories. Not a defect.

**Daily Prices yfinance Refresh** (run 53113928182): refresh completed.
`2027-01-01T08:37:59 ... Done | ok=153 fail=0 | new rows inserted=306 | daily_prices now 2026-12-31 / 153 tickers`.
The `::warning::yf refresh attempt $i failed` and `::error::...all 3 attempts failed` lines are script source
(they contain `$i` / `echo "`), not emitted annotations; no `##[error]`/`##[warning]` annotation exists in the log.

**Secret Rotation Reminder** (run 53117961178): January reminder issue created.
`2027-01-01T09:15:10.3811894Z Created rotation reminder issue #2923 for January 2027 (https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/issues/2923).`
(#2923 is since closed; the current open reminder is #2928.)

**DXY State Update** (run 53148158803): fetched, wrote, committed and pushed.
`2027-01-01T13:57:05.1664751Z [dxy-state-updater] DXY=107.440 SMA20=105.905 5d=+1.01% → trend=STRONG`,
`2027-01-01T13:57:06 ... [main c7af9f96] chore: dxy-state-update [skip ci]`,
`2027-01-01T13:57:11.6439124Z Pushed successfully on attempt 1`,
`2027-01-01T13:57:13.3094243Z Artifact dxy-state-167 has been successfully uploaded! Final size is 372 bytes. Artifact ID is 18404702781`.

**Deals & Freebies Verify & Refresh** (run 53154835066): live API checks all passed.
`2027-01-01T14:54:34.5366864Z API OK  19 categories available`,
`2027-01-01T14:54:35.1834813Z Deal sites: 10`,
`2027-01-01T14:54:35.2927171Z Deals page: HTTP 200 OK`.
Caveats (not failures): `2027-01-01T14:54:35.1657686Z WARNING: 5 deal(s) may have expired!` and the API reports
`Last updated: 2026-02-10T22:00:00-05:00` (data timestamp ~11 months old).

**Edge stability refresh** (run 53229071033): real per-class analysis, then a clean push.
`2027-01-02T01:25:15.0212622Z   CRYPTO     verdict=DECAYING_EDGE        n= 16005 PF= 0.66 WR=  2.6% Sharpe=-0.03  -> edge_stability_CRYPTO.json`
and `FOREX verdict=NO_EDGE`, `COMMODITY NO_EDGE`, `BOND NO_EDGE`, `EQUITY NO_EDGE`, `ETF NO_EDGE`,
`FUTURES INSUFFICIENT_DATA`, `INDEX_STOCK NO_EDGE`; `2027-01-02T01:25:22.2707000Z Pushed successfully on attempt 1`.
The caveat is the result itself: only CRYPTO has any edge signal and it is decaying; the rest are NO_EDGE.

**FINDTORONTOEVENTS.CA Database Backups** (run 53249095628): two of three jobs are clean, one silently lost a database.
- GoDaddy job: `2027-01-02T04:45:46.2097379Z ##[error]InterfaceError: 2013: Lost connection to MySQL server during query`,
  `2027-01-02T04:45:46.2102574Z NOT EXPORTED: ejaguiar1_stocks`,
  `2027-01-02T04:45:46.2107190Z ##[warning]1 database(s) not dumped` and `EXPORTED 8/9 databases`.
  The run is still green and the archive artifact was uploaded (db-backup-2027-01-02.zip, 8 files, 14 MB), so the
  badge hides a partial backup: ejaguiar1_stocks on the GoDaddy host was not dumped.
- backtests job: 3 reconnect warnings (`InterfaceError 2013 ... reconnecting (1/3)` etc.) then recovered:
  `2027-01-02T05:53:05 ... COUNTS OK: all 41098209 dumped rows reconcile with the source`.
- stocks/at_local_picks job: also reconnected after 3 warnings and finished:
  `2027-01-02T06:10:00 ... COUNTS OK: all 258284960 dumped rows reconcile with the source`
  (1.4 GB artifact uploaded).

## Verified
Run ids cross-checked against each workflow's own runs endpoint (path matched); every quoted line is verbatim
timestamped runtime output; counts re-derived from the logs in code.

## What I did NOT do
No workflow YAML or Python edits, no PRs opened, no merges. ~76 unreviewed active workflows remain
(29 had a scheduled latest run). Candidate defects noted but not filed: db-backup-email GoDaddy
ejaguiar1_stocks export loss masked by a green run; deals API data timestamp 2026-02-10.
