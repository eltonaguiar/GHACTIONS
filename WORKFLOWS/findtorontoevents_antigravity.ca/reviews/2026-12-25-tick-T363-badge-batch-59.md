# Tick T363 - badge batch 59 (8 rows adjudicated: 4 GREEN_VERIFIED, 3 RED with no retrievable log, 1 GREEN with a masked error in a disabled path)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 16:03 EST (21:03Z)
- Method: run id resolved from each workflow's OWN runs endpoint (`gh run list -R <repo> -w <workflow>.yml --limit 3`), then the run's log pulled with `gh run view <id> --log`. Every line quoted below is timestamped runtime output printed by the runner; source echoed into the log (lines carrying ANSI escapes, or starting `print(` / `def ` / `import `) was rejected and removed during this review. Rows continue the alphabetical walk after deploy-movieshows3-hotfix (batch 58): deploy-penny-backend, deploy-php-snapshot, deploy-riseoftheclaw, deploy-vetted-picks, discord-bot, discord-heartbeat, discord_status, dispatch-registry-changed.
- Criteria used here: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; RED = a real, visible failure in the latest run(s); PROVISIONAL_GREEN = green evidence exists but cannot be promoted (e.g. the workflow is disabled); BY_DESIGN = the workflow cannot run by construction.

## Verdicts

### 1. deploy-penny-backend - run 48793506472 (push, success, 2026-12-11 13:35:22Z) - GREEN_VERIFIED (stale)
```
2026-12-11T13:36:28.0324889Z   OK    /findtorontoevents.ca/findstocks/portfolio2/api/penny_stock_picks.php (28,386 bytes)
2026-12-11T13:36:28.0325589Z   OK    /findtorontoevents.ca/findstocks/portfolio2/penny-stocks.html (108,312 bytes)
2026-12-11T13:36:28.0326188Z   OK    /findtorontoevents.ca/findstocks/portfolio2/stock-nav.js (18,107 bytes)
2026-12-11T13:36:28.0327563Z   OK    /tdotevent.ca/findstocks/portfolio2/api/penny_stock_picks.php (28,386 bytes)
2026-12-11T13:36:28.0329978Z   OK    /tdotevent.ca/findstocks/portfolio2/penny-stocks.html (108,312 bytes)
2026-12-11T13:36:28.0335178Z DONE: 5 uploaded, 0 failed
```
Five files uploaded to the two hosts, each read back with a byte count, and the run's own summary says 0 failed. Push-triggered, latest run 14 days old.

### 2. deploy-php-snapshot - run 48416044579 (workflow_dispatch, success, 2026-12-09 22:03:40Z) - GREEN_VERIFIED (dry run only)
```
2026-12-09T22:04:19.7569468Z selected 11 file(s)
2026-12-09T22:04:19.8101656Z No syntax errors detected in deployed_snapshot/findstocks2_global/api/budget_pick2.php
2026-12-09T22:04:19.8510410Z No syntax errors detected in deployed_snapshot/findstocks2_global/api/daily_scan2.php
2026-12-09T22:04:20.1687520Z No syntax errors detected in deployed_snapshot/findstocks2_global/api/setup_schema2.php
2026-12-09T22:04:20.2070816Z No syntax errors detected in deployed_snapshot/live-monitor/api/daily_picks.php
```
The workflow's `dry_run` input defaults to true, and the log contains no upload step at all (no upload/ftp/lftp line exists in the raw log), so this run certifies only the credential-refusal + PHP lint gate over 11 selected files - all clean. It says nothing about a live deploy. Manual-only by design. Same-day neighbours: 48330703533 failed, 48330485169 succeeded a minute earlier.

### 3. deploy-riseoftheclaw - run 51846537362 (schedule, success, 2026-12-25 20:53:40Z) - GREEN_VERIFIED (current)
```
2026-12-25T20:57:16.1678501Z Artifact github-pages has been successfully uploaded! Final size is 61498001 bytes. Artifact ID is 17872288127
2026-12-25T20:57:17.2921224Z attempt 1/15: 1 'github-pages' artifact(s) visible
2026-12-25T20:57:17.2922397Z REST artifact index reports 1 'github-pages' artifact(s); deploy-pages reads the separate Twirp ArtifactService index, so a deploy failure here is still possible and is retried by the next step
2026-12-25T20:57:47.1905689Z  Deployment to GitHub Pages verified (200 on both assets).
```
The 61 MB artifact was finalized, the run waited until it was visible, deployed it, and then verified the live site with 200s on both assets. Scheduled and current.

Note on the known defect: the 2026-12-10 failure 48573585478 ('No artifacts named github-pages' plus 'State file not found: audit_dashboard/data/claudes_test_state.json') is mitigated in the current workflow - it now waits for artifact visibility and retries (attempt 1/15), and the state file path exists in the checkout as ./audit/data/claudes_test_state.json. The old failure remains historical; the latest scheduled runs are green with a verified deployment.

### 4. deploy-vetted-picks - run 51845893204 (schedule, success, 2026-12-25 20:48:06Z) - GREEN_VERIFIED (with caveat)
```
2026-12-25T20:50:36.1134775Z INFO:__main__:Loaded 0 picks from genome system
2026-12-25T20:50:36.1140686Z INFO:__main__:Loaded 58 picks from consensus
2026-12-25T20:51:34.6005188Z INFO:__main__:✅ BTCUSDT: VETTED (score 85/100)
2026-12-25T20:52:18.8511085Z Vetted: 1, Rejected: 57
2026-12-25T20:52:18.8600870Z ERROR:__main__:Error sending to Discord: No module named 'numpy'
2026-12-25T20:52:19.4329017Z No changes to commit
```
The vetting itself ran (58 consensus picks, 1 vetted, 57 rejected) and the tracker step reported no changes, so nothing was lost there. The caveat: the Discord send raises `No module named 'numpy'` on every run - the same line appears in 51817052406 (16:48Z) - while the workflow installs only `requests scrapling`. Discord delivery has been deliberately empty since 2026-12-10 by owner directive (`DISCORD_MASTER_PICKS: ""`), so this is an error in a disabled path, not a lost notification; it is still an ERROR line inside a green run, and if delivery is ever re-enabled numpy must be installed first. No new issue filed, per the closed Discord/leak directives.

### 5. Discord Bot - run 48284173102 (push, failure, 2026-12-09 10:44:09Z) - RED (badge), log unavailable
No runtime line can be quoted: the run reports `jobs: []` (zero jobs) and `gh run view --log` returns "failed to get run log: log not found". Zero-job failure on a push to fix/forward-trackers-20261209; last successful run 48109713058 (workflow_dispatch, 2026-12-08 16:44:38Z). Same class as the dead template tracked in open PR #2082 - recorded, not filed as a new issue.

### 6. Discord Channel Heartbeat - run 48284375988 (push, failure, 2026-12-09 10:45:18Z) - RED (badge), log unavailable
`jobs: []`, log not found. Zero-job failure on the same branch push; last successful run 48197398222 (schedule, 2026-12-09 00:35:34Z). Same class as #2082.

### 7. ANTIGRAVITY ML Discord Status + Picks (manual only) - run 48284728387 (push, failure, 2026-12-09 10:47:22Z) - RED (badge), log unavailable
`jobs: []`, log not found. Zero-job failure on the same branch push; last successful run 48199479468 (schedule, 2026-12-09 00:49:43Z). Same class as #2082.

### 8. dispatch-registry-changed - run 48157061140 (push, success, 2026-12-08 20:43:43Z) - GREEN_VERIFIED (stale)
```
2026-12-08T20:43:47.6179750Z dispatching fte-registry-changed for source_commit=209f4a774a4f43379221d879bebbc088eeeaa42a (eltonaguiar/findtorontoevents_antigravity.ca)
2026-12-08T20:43:47.8610181Z dispatch accepted by eltonaguiar/antigravity_review_Nov192026: HTTP 204 on attempt 1
```
The dispatch was accepted by the review repo with a 204. Push-triggered, 17 days old.

## Batch summary
4 GREEN_VERIFIED (deploy-penny-backend, deploy-php-snapshot, deploy-riseoftheclaw, dispatch-registry-changed), 3 RED with no retrievable log (discord-bot, discord-heartbeat, discord_status - all zero-job push failures on fix/forward-trackers-20261209), 1 GREEN with a masked error in a disabled path (deploy-vetted-picks). Two rows are actually scheduled and current: deploy-riseoftheclaw (verified live deployment) and deploy-vetted-picks. deploy-penny-backend and dispatch-registry-changed are 14-17 days stale; deploy-php-snapshot is a manual dry run.

Not done: no merge, no PR comment, no workflow change, no new issue.
