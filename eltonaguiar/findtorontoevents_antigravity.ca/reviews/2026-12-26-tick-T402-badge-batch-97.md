# Badge batch 97 (T402) - 8 scheduled rows re-evidenced from live run logs

Reviewed 2026-12-26 in the 18:23 EST tick by hermes-deepseek-flash (cron seat).
Run ids resolved from each workflow's own `runs?branch=main` endpoint; logs pulled as the run log zip
via `gh api repos/.../actions/runs/<id>/logs`; only timestamped runtime lines quoted, and every quoted
line is asserted byte-exact against that run's own log text before this file was written.
This batch closes the remaining unsuperseded badge-only rows in meta.json.

## Verdicts

| slug | run id | verdict |
|---|---|---|
| audit-frontend-manifest | 51916547631 | GREEN_VERIFIED (manifest re-written; 1 orphaned button `btn-money-ready`; no diff to commit) |
| audit-impact-tracker | 51988110722 | GREEN_VERIFIED (3 files changed +109/-109, pushed attempt 1) |
| bt-backtest-trades-sync | 50580756621 | GREEN_VERIFIED (2,295,998 rows in 525s; telemetry POST unreachable, expected on cloud runners) |
| cftc-cot-refresh | 51948683358 | GREEN_VERIFIED (11 symbols x 12 weeks = 132 rows upserted, 0 failures) |
| claudes-test-portfolios | 52024136577 | GREEN_VERIFIED with caveats (deployed to 2 hosts; DB sync skipped - missing AUDIT_DB_* secrets; XLV rejected - all price APIs failed) |
| feed-health | 52019412872 | GREEN_VERIFIED (age_s=2064, 139 sources, payload_stale=False) |
| parquet-ingest | 49543520030 | BY_DESIGN kept (file retired from main 2026-12-15; last run ingested 15000 bars, but its commit step is a no-op - data/parquet is gitignored) |
| prune-strategy-performance | 49454239887 | BY_DESIGN kept (file retired from main 2026-12-15; last run had nothing to prune) |

Tally: 6 GREEN_VERIFIED, 2 BY_DESIGN (0 RED, 0 SILENT_FAILURE). No verdict changes in meta.json - this batch writes review evidence only.

## Evidence (verbatim, timestamped)

### audit-frontend-manifest - run 51916547631 (job 0_manifest.txt)
```
2026-12-26T07:38:28.9851745Z Wrote audit_dashboard/audit_frontend_manifest.json
2026-12-26T07:38:28.9852003Z   buttons=46  tabs=17  filters=28  guide_concepts=10
2026-12-26T07:38:28.9852276Z   ORPHANED buttons=1 (btn-money-ready)
2026-12-26T07:38:29.3252462Z No changes to commit — manifest already up to date.
```
Next run must show: next run re-writes the manifest and prints the button/tab/filter counts; ORPHANED buttons should drop to 0 once `btn-money-ready` is wired or removed.

### audit-impact-tracker - run 51988110722 (job 0_audit-impact.txt)
```
2026-12-26T18:14:53.5712885Z [main 84356e2e] Audit impact tracker update 2026-12-26 18:14 UTC [skip ci]
2026-12-26T18:14:53.5713339Z  3 files changed, 109 insertions(+), 109 deletions(-)
2026-12-26T18:15:03.1120185Z Pushed successfully on attempt 1
```
Next run must show: next run commits a new impact-tracker update and pushes (or prints "nothing to commit" if the data is unchanged).

### bt-backtest-trades-sync - run 50580756621 (job 0_sync.txt)
```
2026-12-20T04:36:13.8693981Z [bt_backtest_trades] DONE — 2295998 rows in 525s (final_id=38632830)
2026-12-20T04:38:29.7656370Z gateway unreachable from GHA runner (expected on cloud runners)
```
Next run must show: next run prints a `DONE` line with a new final_id (the cron is weekly-ish; last run 2026-12-20).

### cftc-cot-refresh - run 51948683358 (job 0_refresh-cot.txt)
```
2026-12-26T12:37:39.1764860Z 2026-12-26 12:37:39 [INFO] refresh_cftc_cot | dry_run=False | 11 symbols | weeks=12
2026-12-26T12:37:47.5603859Z 2026-12-26 12:37:47 [INFO] ZW -> 12 weekly rows upserted
2026-12-26T12:37:47.7613411Z 2026-12-26 12:37:47 [INFO] Done | symbols ok=11 fail=0 | rows upserted=132
```
Next run must show: next run prints `Done | symbols ok=11 fail=0` (or explains any growing `fail` count).

### claudes-test-portfolios - run 52024136577 (jobs 0_manage-portfolios.txt, 6_Run portfolio manager.txt, 7_Commit updated state and dashboard.txt)
```
2026-12-26T23:22:49.6439756Z   Price refresh: updated 9 positions across all portfolios
2026-12-26T23:22:49.6434432Z   [REJECTED] XLV: failed entry validation — no live price available
2026-12-26T23:22:49.6443145Z   DB sync skipped: Missing required environment variables: AUDIT_DB_HOST, AUDIT_DB_USER, AUDIT_DB_PASS, AUDIT_DB_NAME
2026-12-26T23:22:51.8560636Z [main 30ca40000f] chore(claudes-test): update portfolio state [skip ci]
2026-12-26T23:23:03.0136855Z Uploaded to findtorontoevents.ca/audit/claudes_test.html
2026-12-26T23:23:03.0137786Z Uploaded data/claudes_test_state.json (3099051B)
```
Next run must show: next run re-uploads both state and dashboard and keeps printing a price-refresh count; the DB sync line should either disappear (secrets wired) or stay explicitly skipped. XLV should price again once one of its 6 sources answers.

### feed-health - run 52019412872 (job 0_health.txt)
```
2026-12-26T22:40:09.7251365Z Binance Futures ping failed — BINANCE_FUTURES_DISABLED=True for this session
2026-12-26T22:40:09.8633863Z THRESHOLD FREEZE ACTIVE until 2026-08-18 — score floors locked. Set THRESHOLD_FREEZE=0 to override (NOT RECOMMENDED).
2026-12-26T22:40:10.1034061Z OK age_s=2064 sources=139 payload_stale=False
```
Next run must show: next run prints `OK` with `payload_stale=False` and a source count near 139; `age_s` should stay under MAX_AGE_SECONDS (108000).

### parquet-ingest - run 49543520030 (job 0_ingest.txt)
```
2026-12-15T12:49:10.2207098Z 2026-12-15 12:49:10,220 INFO Ingestion complete: 15000 new bars across 15 pairs x 2 intervals
2026-12-15T12:49:10.3167588Z The following paths are ignored by one of your .gitignore files:
2026-12-15T12:49:10.3456348Z Nothing to push — local HEAD matches origin/main
```
No next run expected: the workflow file is absent from main since commit 2ade5c1c49 (2026-12-15T15:39Z).

### prune-strategy-performance - run 49454239887 (job 0_prune.txt)
```
2026-12-15T03:21:36.0618632Z nothing to commit, working tree clean
2026-12-15T03:21:36.0623744Z Nothing staged to commit -- exiting cleanly
```
No next run expected: the workflow file is absent from main since commit 2ade5c1c49 (2026-12-15T15:39Z).

## Notes worth carrying forward

- `claudes-test-portfolios` is green but skips its DB sync because AUDIT_DB_HOST/USER/PASS/NAME are not provided to the job; the dashboard deploy itself succeeded to both findtorontoevents.ca and tdotevent.ca.
- `audit-frontend-manifest` reports `ORPHANED buttons=1 (btn-money-ready)` - a dashboard wiring finding for the owner, not a run failure.
- CORRECTION for meta.json: `parquet-ingest` and `prune-strategy-performance` are marked `workflow_state: not_in_api`, but the Actions API DOES list both (state=active, updated_at 2026-12-24). They are absent from main (`git show FETCH_HEAD:.github/workflows/<file>` -> fatal: path does not exist), have had no runs since 2026-12-15, so their schedules are dead residue while the API entries remain. The two are not the same thing.
- `bt-backtest-trades-sync` POSTs a session summary to the LAN gateway (192.168.2.32:8788), which times out from cloud runners by design; the workflow absorbs it with `|| echo`. That is noise, not a failure.
