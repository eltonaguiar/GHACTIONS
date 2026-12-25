# Tick T360 - badge batch 56 (8 rows adjudicated: 4 GREEN_VERIFIED, 2 RED, 1 PROVISIONAL_GREEN, 1 BY_DESIGN)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 14:19 EST (19:19Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`repos/<repo>/actions/workflows/<file>/runs?per_page=3`, plus `?event=schedule` where the event window matters), then the run's log pulled with `gh run view <id> --log`. Every line quoted below is timestamped runtime output printed by the runner; source echoed into the log (lines starting `^[[36;1m`, `print(`, `def `) is rejected. Rows continue the alphabetical walk after dashboard-pick-trader (batch 55): data-pipeline-test, db-backup-email, db-credentials-test, db-freshness-guardian, db-password-leak-guard, db-secret-scan, db-sync-bidirectional, db-sync-to-mirror.
- Criteria used here: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; RED = a real, visible failure in the latest run(s); PROVISIONAL_GREEN = green evidence exists but cannot be promoted (e.g. the workflow is disabled); BY_DESIGN = the workflow cannot run by construction.

## Verdicts

### 1. data-pipeline-test - run 51827682967 (schedule, success, 2026-12-25 18:15:32Z) - GREEN_VERIFIED
```
2026-12-25T18:19:12.9466222Z OK BTC/USDT: 300 rows
2026-12-25T18:19:12.9466606Z OK ETH/USDT: 300 rows
2026-12-25T18:19:12.9466957Z OK EUR/USD: 43 rows
2026-12-25T18:19:28.2533165Z    2c9b3ae9d..d445019b6  HEAD -> main
2026-12-25T18:19:28.2534460Z Pushed successfully on attempt 2
```
The healthcheck fetched real data from all three sources (Binance is geo-blocked here with "Service unavailable from a restricted location", so the okx fallback served the BTC/ETH rows) and the report commit landed. Attempt 1 was rejected (`! [rejected] HEAD -> main (fetch first)`) and the retry wrapper rebased and pushed on attempt 2 - a retry message alone is not the verdict, the terminal "Pushed successfully" line is.

### 2. db-backup-email - run 51725671208 (schedule, failure, 2026-12-25 04:37:03Z) - RED
```
2026-12-25T06:04:24.5648781Z ##[error]ConnectionTimeoutError: 2003: Can't connect to MySQL server on 'p3plzcpnl508313.prod.phx3.secureserver.net:3306' (timed out)
2026-12-25T05:30:51.8606683Z Artifact db-backup-backtests-bt_backtest_trades-51725671208 has been successfully uploaded! Final size is 3012939201 bytes.
```
The GoDaddy dump leg failed after ~12 minutes of connection timeouts on every database (host unreachable from the runner), and the run concluded failure. The two 50webs legs did real work and uploaded artifacts (backtests dump 3,012,939,201 bytes + manifest). So this is a loud partial failure, not the silent one the old note described: the previous two days' scheduled runs (51510541662, 51248508560) succeeded, today's did not. The older SILENT_FAILURE defect note (a partial backup being indistinguishable from a complete one) stays relevant to the code but is not what this run showed.

### 3. db-credentials-test - run 45758301886 (workflow_dispatch, success, 2026-11-26 04:56:00Z) - PROVISIONAL_GREEN (bounded)
```
2026-11-26T04:56:53.2376887Z ejaguiar1_stocks             OK       464 tables  (0.4s)
2026-11-26T04:56:53.2377769Z 10/10 databases authenticated from GitHub Actions
```
The last run proved all ten databases authenticate with their real table counts. It cannot be promoted: the workflow is `disabled_manually` and dispatch-only, so no new run can occur unless it is re-enabled. Bounded verdict, not a defect.

### 4. db-freshness-guardian - run 51834241140 (schedule, success, 2026-12-25 19:09:34Z) - GREEN_VERIFIED
```
2026-12-25T19:10:30.5032322Z DB freshness GREEN -- all checks GREEN
2026-12-25T19:10:31.2902712Z Artifact db-freshness-report has been successfully uploaded! Final size is 676 bytes. Artifact ID is 17866898911
```
The `--strict` verdict step ran (not skipped) and printed GREEN, and the report artifact was finalized. Caveat recorded, not called a defect: the report is 676 B and the log does not print per-database row counts, so the GREEN is the gate's own statement rather than an independently visible measurement.

### 5. db-password-leak-guard - run 51821544469 (pull_request, success, 2026-12-25 17:24:56Z) - GREEN_VERIFIED
```
2026-12-25T17:25:40.0485758Z Scanning additions between 051e5af0b7448fa5c0016999871836b0a56ecb9b and 46033224d6e76bc67f63aae1b717c890b7c70ea3 ...
2026-12-25T17:25:40.0500707Z ##[notice]DB_PASSWORDS_JSON is not available here (fork PR or secret absent) - falling back to the weak-suffix pattern.
2026-12-25T17:25:40.0637066Z OK - no new hardcoded DB password literals.
```
This workflow only triggers on pull_request, so there is no main-branch run to cite - the newest PR run is the evidence. It genuinely scanned a diff range and cleared it. Caveat: with DB_PASSWORDS_JSON unavailable it ran the weak-suffix fallback rather than the exact-literal scan, so "no new literals" is weaker than the strong-pattern verdict.

### 6. db-secret-scan - no run possible - BY_DESIGN
```
(no current run) workflow_state=disabled_manually; no YAML on main
(historical) run 27000447160, 2026-06-05, pull_request, failure, branch fix/md-action-items-2026-06-05
```
The workflow is disabled and has no definition on the default branch, so it can never produce a run to adjudicate. The only historical run is a June failure on a side branch. Classified BY_DESIGN (residue), not reviewed further.

### 7. db-sync-bidirectional - run 51757184678 (schedule, success, 2026-12-25 08:42:43Z) - GREEN_VERIFIED
```
2026-12-25T08:44:05.0695529Z   Applied: 18, Skipped: 1, Conflicts: 0, Errors: 0
2026-12-25T08:44:05.0695814Z   Marked 19 entries as synced on source
2026-12-25T08:44:07.1646722Z   Applied: 112, Skipped: 0, Conflicts: 0, Errors: 0
2026-12-25T08:44:07.1647058Z   Marked 112 entries as synced on source
2026-12-25T08:44:21.9531397Z ##[warning]***/fc/api answered HTTP 403 ('{"error":"Forbidden"}'); this run cannot confirm the served list state here
```
Both directions moved real rows (18 and 112 applied, 0 errors, both marked synced) and the fold probe wrote one row per key with `fold_ok=True`. One host 403'd its fc/api diagnostic - a warn-only leg, recorded. No `Export attempt N failed` line appears in this run, so the old export-masking defect class was not observed here; the earlier SILENT_FAILURE verdict cited run 48747861868 and is superseded by this run.

### 8. db-sync-to-mirror - schedule run 51744465525 RED held; dispatch run 51781864054 GREEN
```
2026-12-25T07:58:07.6602652Z Total exported: 8/8 in 284s
2026-12-25T07:58:32.0739606Z ##[error]db-sync: 8/8 databases exported cleanly; a partial sync is a failure, not a green run
2026-12-25T07:58:32.0745588Z ##[error]db-sync: ***_stocks: 306 table(s) failed (***_stocks.crypto_patterns: OperationalError: MySQL Connection not available; ...
--- later dispatch, same workflow ---
2026-12-25T12:11:42.2862800Z    ***_stocks  chunk 1 OK (offset 0 -> 357261343)
2026-12-25T12:19:47.2277502Z    ***_stocks  OK (method=exec, sql=267665839 bytes)
2026-12-25T12:19:58.8915690Z | **Databases** | 8/8 exported cleanly |
```
The 07:05Z scheduled run exported all 8 databases but the import into the mirror failed with 306 stocks tables erroring `MySQL Connection not available` - a real, visible failure (the Summary step correctly refused to call it green). Two later manual dispatches (11:04Z failure, 12:01Z success) show the same host flakiness, and the 12:01Z dispatch imported every database cleanly with byte counts. RED is kept for the scheduled path because the schedule leg failed today; the workflow itself recovers on retry.

## Batch summary
4 GREEN_VERIFIED (data-pipeline-test, db-freshness-guardian, db-password-leak-guard, db-sync-bidirectional), 2 RED (db-backup-email, db-sync-to-mirror), 1 PROVISIONAL_GREEN (db-credentials-test, disabled), 1 BY_DESIGN (db-secret-scan, disabled/dark). Two of the eight rows had stale verdicts that this tick corrects: db-sync-bidirectional SILENT_FAILURE -> GREEN_VERIFIED (old note cited a run from 2026-12-11), db-backup-email SILENT_FAILURE -> RED (today's run failed loudly on GoDaddy timeouts). Recurring theme: mirror/GoDaddy host reachability from the self-hosted runners - four separate rows in this batch hit connection timeouts or 403s against remote MySQL/PHP hosts while their retry legs succeeded. This is already tracked: open issue #2741 reports torontoevent.net (GoDaddy 132.148.176.163) unreachable on 21/80/443/22 since ~02:00Z, which matches today's GoDaddy MySQL timeout (db-backup-email) and the mirror import failures - no new issue filed.
