# Tick T361 - badge batch 57 (8 rows adjudicated: 5 GREEN_VERIFIED, 1 GREEN_VERIFIED no-op, 2 PROVISIONAL_GREEN)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 15:10 EST (20:10Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`repos/<repo>/actions/workflows/<workflow-id>/runs?per_page=4`, workflow id from the workflows listing, never a neighbouring workflow's id), then the run's log pulled with `gh run view <id> --log`. Every line quoted below is timestamped runtime output printed by the runner; source echoed into the log (lines carrying the `^[[36;1m` escape or starting `print(` / `def `) is rejected and was removed during this review. Rows continue the alphabetical walk after db-sync-to-mirror (batch 56): deals-refresh, dependabot-updates, deploy-alpha-dashboard, deploy-bestiejob-page, deploy-competition-to-site, deploy-fc-api-env-godaddy, deploy-fc-api-hotfix, deploy-fc-frontend.
- Criteria used here: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; RED = a real, visible failure in the latest run(s); PROVISIONAL_GREEN = green evidence exists but cannot be promoted (e.g. the workflow is disabled); BY_DESIGN = the workflow cannot run by construction.

## Verdicts

### 1. deals-refresh - run 50825024935 (schedule, success, 2026-12-21 14:42:06Z) - GREEN_VERIFIED
```
verify-deals	UNKNOWN STEP	2026-12-21T16:01:27.1251258Z Deals page: HTTP 200 OK
verify-deals	UNKNOWN STEP	2026-12-21T16:01:27.2363223Z Search "starbucks": 1 birthday freebie matches
verify-deals	UNKNOWN STEP	2026-12-21T16:01:27.2363922Z   Search is working correctly.
```
Both legs did real work against the live site: the deals page answered 200 and the search API returned a parseable JSON body with a non-zero match count, which the script itself gates on (`::error::search returned 0 Starbucks results` never fired). The latest run of any event is a push on a side branch (51675942163, failure, `fix/worktree-rm-guard`, 2026-12-24) whose log is no longer retrievable ("failed to get run log: log not found"); it is not the main-branch path and cannot be adjudicated - recorded, not counted as RED.

### 2. dependabot-updates - run 50826836377 (dynamic, success, 2026-12-21 14:51:28Z) - GREEN_VERIFIED
```
Dependabot	UNKNOWN STEP	2026-12-21T14:52:32.1958174Z 2026/12/21 14:52:32 INFO <job_1808013399> Finished job processing
Dependabot	UNKNOWN STEP	2026-12-21T14:52:43.3624677Z | updated        | ccxt ( to 4.5.98 ) |
Dependabot	UNKNOWN STEP	2026-12-21T14:52:55.7366348Z 🤖 ~ finished ~
```
This is a GitHub-managed dynamic workflow (`dynamic/dependabot/dependabot-updates`) - there is no YAML of ours to review; the row is a real run of the updater. It processed a job and updated the ccxt Dependabot PR to 4.5.98. The verdict covers the runs only, not code we own.

### 3. deploy-alpha-dashboard - run 51720931713 (push, success, 2026-12-25 03:59:22Z) - GREEN_VERIFIED
```
deploy	UNKNOWN STEP	2026-12-25T04:00:07.0885573Z  Uploaded index.html (191291 bytes)
deploy	UNKNOWN STEP	2026-12-25T04:00:07.0885966Z  findtorontoevents.ca/alpha/ deployed
deploy	UNKNOWN STEP	2026-12-25T04:00:19.0902270Z findtorontoevents.ca/alpha/:  200
deploy	UNKNOWN STEP	2026-12-25T04:00:19.0902934Z ***/alpha/:      200
deploy	UNKNOWN STEP	2026-12-25T04:00:19.0903265Z  findtorontoevents.ca LIVE
deploy	UNKNOWN STEP	2026-12-25T04:00:19.0903595Z  *** LIVE
```
The dashboard was actually uploaded (191291 bytes) and both live URLs answered 200 afterwards. `/alpha/ directory already exists` is the mkdir guard, not a failure. An earlier push run (51676362063) on `fix/worktree-rm-guard` failed, but the main-branch deploy after it succeeded.

### 4. deploy-bestiejob-page - run 45782977682 (workflow_dispatch, success, 2026-11-26 08:25:05Z) - PROVISIONAL_GREEN
```
deploy	UNKNOWN STEP	2026-11-26T08:25:45.7886623Z No changes to deploy.
deploy	UNKNOWN STEP	2026-11-26T08:25:45.8285538Z OK: 31 public rows, all redistribute=true
```
The run fetched gh-pages, found nothing to change, and validated 31 public rows (all redistributable). Cannot be promoted: the workflow is `disabled_manually`, dispatch-only, so no newer run can exist unless it is re-enabled. "No changes to deploy" is the manifest working, not a failure.

### 5. deploy-competition-to-site - run 51837021026 (workflow_run, success, 2026-12-25 19:32:36Z) - GREEN_VERIFIED (verified no-op)
```
deploy	Skip when the upstream run changed nothing (workflow_run only)	2026-12-25T19:33:32.9034501Z   SITE: https://findtorontoevents.ca
deploy	Skip when the upstream run changed nothing (workflow_run only)	2026-12-25T19:33:34.5996815Z skip: every sentinel artefact already matches the live copy
```
The deploy script hashed each sentinel artefact against the live copy and found them all identical, so it skipped the upload - the comparison ran against the real site, which is the manifest working, not a masked failure. Four consecutive workflow_run runs today all succeeded.

### 6. deploy-fc-api-env-godaddy - run 45782984062 (workflow_dispatch, success, 2026-11-26 08:25:07Z) - PROVISIONAL_GREEN
```
deploy-env	UNKNOWN STEP	2026-11-26T08:25:17.5158818Z OK .env prepared (MYSQL_USER=***, google=False)
deploy-env	UNKNOWN STEP	2026-11-26T08:25:20.2883779Z fc/api/.env deployed to GoDaddy
deploy-env	UNKNOWN STEP	2026-11-26T08:25:24.1578280Z OK DB connected
```
The run prepared and deployed the .env, then read `get_my_creators` back from the live API and confirmed the DB connection. Cannot be promoted: `disabled_manually`, dispatch-only.

### 7. deploy-fc-api-hotfix - run 51735578480 (push, success, 2026-12-25 05:56:40Z) - GREEN_VERIFIED
```
deploy	UNKNOWN STEP	2026-12-25T05:58:36.9730630Z ft_test_db findtorontoevents.ca/fc/api: 412B, database='connected', tables_present=['friendt_events', 'friendt_friends', 'friendt_hangouts', 'users']
deploy	UNKNOWN STEP	2026-12-25T05:58:36.9731566Z diag findtorontoevents.ca/fc/api: user_id=2 creator_count=128 creators_bytes=163853 sync_version=1078 updated_at=2026-12-25 04:26:46 email=zerounderscore@gmail.com queued_rows=1 site=findtorontoevents.ca
deploy	UNKNOWN STEP	2026-12-25T05:58:36.9745241Z All endpoint checks passed.
```
The post-deploy verification checked every endpoint on all four site names, each reporting a connected database with the expected tables, and the script's own gate printed "All endpoint checks passed." Three prior runs failed (e.g. 51683249846: `connect attempt 1/3 failed: timed out` x3, then `##[error]*** status.php HTTP 0`, `VERIFICATION FAILED (2 check(s))`) - host reachability flake, recovered by this run.

### 8. deploy-fc-frontend - run 51720931688 (push, success, 2026-12-25 03:59:22Z) - GREEN_VERIFIED
```
deploy	UNKNOWN STEP	2026-12-25T04:00:13.0164522Z Deployed 16 files to ***/fc/
deploy	UNKNOWN STEP	2026-12-25T04:00:24.1011382Z https://***/fc/ -> HTTP 200
deploy	UNKNOWN STEP	2026-12-25T04:00:24.4034911Z https://findtorontoevents.ca/fc/ -> HTTP 200
```
16 files were actually uploaded and both front-end URLs answered 200 afterwards. An earlier `fix/worktree-rm-guard` push run failed, but the main-branch deploy after it succeeded.

## Batch summary
6 GREEN (5 GREEN_VERIFIED: deals-refresh, dependabot-updates, deploy-alpha-dashboard, deploy-fc-api-hotfix, deploy-fc-frontend; plus deploy-competition-to-site as a verified no-op), 2 PROVISIONAL_GREEN (deploy-bestiejob-page, deploy-fc-api-env-godaddy - both disabled_manually). No RED in this batch. Recurring theme carried over from batch 56: remote-host reachability from the runners - deploy-fc-api-hotfix's earlier failures were connection timeouts to the GoDaddy host, the same class tracked by open issue #2741. Not filed again.
