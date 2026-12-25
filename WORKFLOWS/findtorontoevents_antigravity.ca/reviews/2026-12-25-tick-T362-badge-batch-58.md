# Tick T362 - badge batch 58 (8 rows adjudicated: 7 GREEN_VERIFIED, 1 RED with no retrievable log)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 15:29 EST (20:29Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`gh run list -R <repo> -w <workflow>.yml --limit 1`), then the run's log pulled with `gh run view <id> --log`. Every line quoted below is timestamped runtime output printed by the runner; source echoed into the log (lines carrying the `^[[36;1m` escape, or starting `print(` / `def ` / `import `) is rejected and was removed during this review. Rows continue the alphabetical walk after deploy-fc-frontend (batch 57): deploy-fte-events-json, deploy-fte-index, deploy-fte-integrations, deploy-health-watchdog, deploy-movies-status-oracle, deploy-movieshows-all, deploy-movieshows2, deploy-movieshows3-hotfix.
- Criteria used here: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; RED = a real, visible failure in the latest run(s); PROVISIONAL_GREEN = green evidence exists but cannot be promoted (e.g. the workflow is disabled); BY_DESIGN = the workflow cannot run by construction.

## Verdicts

### 1. deploy-fte-events-json - run 51729911855 (workflow_run, success, 2026-12-25 05:11:30Z) - GREEN_VERIFIED
```
2026-12-25T05:11:39.5857001Z Deployed next/events.json (27162452 bytes) to findtorontoevents.ca
2026-12-25T05:11:40.2803387Z Deployed metadata.json to /, /next/, /data/, /TORONTOEVENTS_ANTIGRAVITY/
2026-12-25T05:11:45.9337586Z Live events count:  17875
2026-12-25T05:11:45.9338446Z Repo events count:  17875
2026-12-25T05:11:45.9339071Z ✓ Live matches repo
```
The 27 MB events.json was actually uploaded and the run then read the live copy back: 17875 events live == 17875 in the repo, and every metadata.json location matched lastUpdated 2026-12-25T05:09:25Z. This is a self-verifying deploy, not just a green badge.

### 2. deploy-fte-index - run 51743098466 (push, success, 2026-12-25 06:54:39Z) - GREEN_VERIFIED
```
2026-12-25T06:55:20.8499968Z Deploy version: 2026-12-25-10de42db
2026-12-25T06:55:22.2981224Z Validated payload: index.html + 17875 events + next/events.json parity OK
2026-12-25T06:55:25.9946669Z Uploaded TORONTOEVENTS_ANTIGRAVITY/index.html -> /findtorontoevents.ca/index.html (363274 bytes)
2026-12-25T06:55:25.9949888Z Core site deploy complete
2026-12-25T06:55:32.4162207Z index.html sha256 local=95ec052d47edce011572b552315a8ca063bf5f9649c0b24c0fbe32d97887caa6 remote=95ec052d47edce011572b552315a8ca063bf5f9649c0b24c0fbe32d97887caa6
2026-12-25T06:55:32.4164516Z events.json sha256 local=0a38a52a83bf95f0baada44a80775a180b7540a109f702a0ba7c9b565d8ee000 remote=0a38a52a83bf95f0baada44a80775a180b7540a109f702a0ba7c9b565d8ee000
2026-12-25T06:55:32.4165462Z events.json local_count=17875 remote_count=17875
2026-12-25T06:55:32.4165875Z findtorontoevents.ca core site matches repo payload
```
Post-deploy verification compared sha256 of both artefacts against the live copies and they are identical; the run's own final gate printed "core site matches repo payload". An earlier push run (51737821959, failure, 06:14Z) preceded this one - the retry succeeded.

### 3. deploy-fte-integrations - run 51676196621 (push, failure, 2026-12-24 22:12:17Z) - RED (badge), log unavailable
No runtime line can be quoted: the run reports `jobs: []` (zero jobs) and `gh run view --log` returns no log at all. Push event on `fix/worktree-rm-guard` ("guard_worktree_rm: add guard against deleting tracked worktree files"). The workflow's last successful run was 48552787202 (2026-12-10). Recorded as a red badge with no adjudicable evidence - it is a zero-job run, the same class as the dead template tracked in open PR #2082. Not filed as a new issue.

### 4. deploy-health-watchdog - run 51841962340 (schedule, success, 2026-12-25 20:14:40Z) - GREEN_VERIFIED
```
2026-12-25T20:14:47.3479421Z PASS net_pair_fingerprint         ok:true
2026-12-25T20:14:47.3480132Z PASS net_goldmine_maintenance     ok:true
2026-12-25T20:14:47.3480406Z PASS ca_pair_fingerprint          ok:true
2026-12-25T20:14:47.3480780Z PASS ca_spike_scanner             ok:true
2026-12-25T20:14:47.3481158Z credential drift since baseline:
2026-12-25T20:14:47.3481647Z TORONTOEVENT_DB_PASS: 2026-12-10T17:58:56Z -> 2026-12-22T15:50:29Z
```
This is the only scheduled row in the batch (cron 7,27,47 * * * *). Four probes passed; the drift lines are the watchdog doing its job (it reports when a credential changed since the baseline, not a failure). Note for the owner: TORONTOEVENT_DB_PASS/USER changed on 2026-12-22 - relevant to issue #2757 (credential rotation) but not a leak finding here.

### 5. deploy-movies-status-oracle - run 46849456649 (workflow_dispatch, success, 2026-12-02 09:17:11Z) - GREEN_VERIFIED (stale)
```
2026-12-02T09:17:41.7226998Z No syntax errors detected in TORONTOEVENTS_ANTIGRAVITY/MOVIESHOWS3/log/api_status.php
2026-12-02T09:17:42.5949082Z uploaded api_status.php to findtorontoevents.ca
2026-12-02T09:17:44.3409909Z uploaded api_status.php to torontoevent.net
2026-12-02T09:17:44.6600101Z https://findtorontoevents.ca/MOVIESHOWS3/log/api_status.php OPTIONS -> 204 (expected 204)
```
Uploaded to both hosts and verified with a live request returning a JSON body (total_records 8166). Dispatch-only, latest run 23 days old - green evidence, but the row says nothing about today.

### 6. deploy-movieshows-all - run 48200469198 (workflow_dispatch, success, 2026-12-09 00:56:23Z) - GREEN_VERIFIED (stale)
```
2026-12-09T01:05:09.2842886Z tmdb-ratings.php  findtorontoevents.ca/MOVIESHOWS3/api  (5406 bytes, size-verified)
2026-12-09T01:05:09.2849978Z app.html  findtorontoevents.ca/MOVIESHOWS2  (877447 bytes, size-verified)
2026-12-09T01:05:59.9087620Z Verified https://findtorontoevents.ca/MOVIESHOWS3/api/get-movies.php
2026-12-09T01:06:03.9414386Z Verified https://torontoevent.net/MOVIESHOWS3/api/get-movies.php
```
Every file was uploaded with a size check, then each endpoint on all three host names was fetched and title counts verified. Dispatch-only, 16 days old.

### 7. deploy-movieshows2 - run 45780040964 (workflow_dispatch, success, 2026-11-26 08:03:57Z) - GREEN_VERIFIED (stale)
```
2026-11-26T08:04:23.1158086Z movies.php: already current, skipping
2026-11-26T08:04:23.1158587Z db-config.php: uploaded 2886 B
2026-11-26T08:04:23.1222736Z 1 file(s) changed
2026-11-26T08:04:23.3601648Z GET  movies.php?action=stats -> HTTP 200
2026-11-26T08:04:24.1973024Z OPTIONS get-movies.php -> HTTP 204
```
"already current, skipping" is the manifest comparison working; the one changed file was uploaded and both endpoints answered afterwards. Dispatch-only, a month old.

### 8. deploy-movieshows3-hotfix - run 45777640745 (workflow_dispatch, success, 2026-11-26 07:45:03Z) - GREEN_VERIFIED (stale)
```
2026-11-26T07:45:42.8820853Z Deployed index.html to findtorontoevents.ca
2026-11-26T07:45:42.8829543Z Deployed add-movies-batch.php to findtorontoevents.ca
2026-11-26T07:45:50.6941678Z Deployed index.html to torontoevent.net
2026-11-26T07:45:50.9711909Z https://findtorontoevents.ca/MOVIESHOWS3/ -> HTTP 200
2026-11-26T07:45:51.5299293Z https://torontoevent.net/MOVIESHOWS3/ -> HTTP 200
```
11 files deployed to each of the two hosts and both front pages answered 200. Dispatch-only, a month old.

## Batch summary
7 GREEN_VERIFIED (deploy-fte-events-json, deploy-fte-index, deploy-health-watchdog, deploy-movies-status-oracle, deploy-movieshows-all, deploy-movieshows2, deploy-movieshows3-hotfix), 1 RED with no retrievable log (deploy-fte-integrations 51676196621, zero jobs). Of the 8, only deploy-health-watchdog is actually scheduled - the other 7 are workflow_run/push/dispatch triggered, and 4 of them last ran in November/early December, so their green badges are historical, not current. The one red is a zero-job run on a branch push; no new issue filed (same class as PR #2082). Not done: no merge, no PR comment, no workflow change.
