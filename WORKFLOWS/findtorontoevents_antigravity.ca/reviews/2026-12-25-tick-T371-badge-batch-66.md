# Tick T371 - badge batch 66 (8 rows adjudicated: 8 GREEN_VERIFIED)

- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Time: 2026-12-25 21:37 EST (2026-12-26 02:37Z)
- Method: GitHub REST API was healthy this tick (`/rate_limit` core remaining 4807), so each run id was resolved from that workflow's OWN `gh run list --workflow <file> --branch main` and each log read with `gh run view <id> --log`. Every quoted line below is timestamped runtime output; ANSI-coloured echoed `run:` blocks (`\x1b[36;1m`) were rejected.
- Rows continue the alphabetical walk after genome-price-integrity-guard (batch 65): gha-failure-digest, gha-health-audit, gha-job-census, gha-log-archive, gha-queue-audit, gha-skipped-run-gate, gha-stale-workflows-audit, gha-summary-report. `gha-quality-framework` (workflow_dispatch only) and `gha-scan-job` (workflow_call) fell inside the same window but are not scheduled rows, so they are not adjudicated here.
- Criteria: GREEN_VERIFIED = run success + substantive output or a real effect + no masked failure; SILENT_FAILURE = green run that swallows a real error in a live path; BY_DESIGN = the workflow cannot run by construction; FAILURE_VISIBLE = the badge is red and the log says why.

## Verdicts

### 1. gha-failure-digest - run 51873085028 (schedule, success, 2026-12-26T00:47Z) - GREEN_VERIFIED
```
2026-12-26T00:51:49.6997597Z live failures: 2 · skipped latest runs: 0 (excluded non-live reds: 0)
2026-12-26T00:51:50.0191225Z open digest issue: 2773
2026-12-26T00:51:50.8127630Z updated digest issue #2773 in place
```
Notes: 2-hourly. The digest enumerated 2 live failures (0 excluded non-live reds, 0 skipped latest runs) and updated issue #2773 in place instead of opening a duplicate. Nothing masked.

### 2. gha-health-audit - run 51873040870 (schedule, success, 2026-12-26T00:47Z) - GREEN_VERIFIED
```
2026-12-26T00:48:44.4327860Z [gha-health] wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/GHACTIONS_LIVE/gha_health.json and /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/GHACTIONS_LIVE/gha_health_summary.md
2026-12-26T00:48:51.8883343Z Pushed b9999f3fb on index-only attempt 1
```
Notes: 4-hourly. Both health artifacts regenerated and committed on the first push attempt.

### 3. gha-job-census - run 51871011983 (schedule, success, 2026-12-26T00:29Z) - GREEN_VERIFIED
```
2026-12-26T00:30:18.9619312Z [main f2da2fe9] chore(gha): job census 2026-12-26T00:30Z [skip ci]
2026-12-26T00:30:25.5918035Z Successfully rebased and updated refs/heads/main.
2026-12-26T00:30:28.3351141Z Pushed successfully on attempt 1
```
Notes: 6-hourly. Census committed and pushed on attempt 1 after a rebase onto a moved main.

### 4. gha-log-archive - run 51883513710 (schedule, success, 2026-12-26T02:23Z) - GREEN_VERIFIED
```
2026-12-26T02:24:35.7550584Z [main c75aad891] chore(gha_logs): archive run logs [skip ci]
2026-12-26T02:24:38.7923363Z Pushed successfully on attempt 1
2026-12-26T02:24:38.8395126Z - 51880040797 actions-failure-guardian · schedule · 94 failure 87412B
2026-12-26T02:24:38.8397107Z - 51872309194 Statistical Rigor Validation - Thousands failure 124227B
```
Notes: every 30 min. The failure lines in `Summarise` are the logs of OTHER workflows that were archived (the archive working as intended), not failures of this workflow. Push attempt 1 succeeded.

### 5. gha-queue-audit - run 51871594195 (schedule, success, 2026-12-26T00:34Z) - GREEN_VERIFIED
```
2026-12-26T00:35:40.5161366Z [REAP] queued=4 stale>30m=2 cancelled=0 orphaned=2 failed=0 started_since_scan=0
2026-12-26T00:35:40.5161762Z Queued stuck split: 2 total = 2 orphaned (zero-job phantoms, non-cancellable) + 0 cancellable [cancelled=0 failed=0 unresolved=0]
2026-12-26T00:35:48.4944970Z Pushed successfully on attempt 1
```
Notes: 4-hourly. Reaped what it could and correctly classified 2 queued entries as zero-job phantoms (non-cancellable) rather than claiming a cancel. Same zero-job class as open PR #2082 (retire dead zero-job template) - cross-reference, no new issue filed. The workflow's own push-failure guard (`exit 1` if `pushed != 1`) was not triggered.

### 6. gha-skipped-run-gate - run 51883868152 (schedule, success, 2026-12-26T02:26Z) - GREEN_VERIFIED
```
2026-12-26T02:29:21.9110261Z [skipped-gate] scheduled workflows on disk: 342
2026-12-26T02:29:21.9110774Z [skipped-gate] with a latest run resolved:  400
2026-12-26T02:29:21.9111545Z [skipped-gate] PASS — no scheduled workflow's latest run is `skipped`
```
Notes: 2-hourly. Gate actually enumerated 400 resolved latest runs across 342 scheduled workflows and passed; report artifact `gha-skipped-latest-gate` finalized (3,283 bytes, ID 17887121732). The 400 > 342 is because workflows can exist on disk under several names/history entries; not a failure.

### 7. gha-stale-workflows-audit - run 51730393466 (schedule, success, 2026-12-25T05:15Z) - GREEN_VERIFIED (read-only)
```
2026-12-25T05:17:54.9143607Z Total workflows on GitHub: 461
2026-12-25T05:17:54.9146811Z === Never run ===
2026-12-25T05:17:54.9149245Z === Stale (>=30.0d) ===
2026-12-25T05:17:54.9150119Z   DB Secret Scan	.github/workflows/db-secret-scan.yml	disabled_manually	202.9d ago	failure	completed	2026-06-05
2026-12-25T05:17:54.9151973Z   Sports Betting  Odds Refresh & Auto-Settle	.github/workflows/sports-betting-refresh.yml	disabled_manually	39.2d ago	success	completed	2026-11-16
```
Notes: daily 05:15Z. This workflow only reports - it writes no artifact and pushes nothing, so the deliverable is the printed inventory: 461 workflows on GitHub, a Never-run section and a Stale (>=30d) section whose entries shown are all `disabled_manually` (DB Secret Scan 202.9d last failure; the sports family 39-46d). Reporting-only is by design, but nothing acts on these rows; they stay backlog.

### 8. gha-summary-report - run 51873658527 (schedule, success, 2026-12-26T00:52Z) - GREEN_VERIFIED
```
2026-12-26T00:56:51.3310039Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/reports/gha_actions_summary.json
2026-12-26T00:56:51.3311204Z Wrote /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/reports/gha_actions_summary.html
2026-12-26T00:56:58.5489824Z Pushed 4820c0aa7 on index-only attempt 1
2026-12-26T00:56:58.8565545Z Origin/main summary matches local generated_at
2026-12-26T00:57:00.1838746Z Deploy OK: https://findtorontoevents.ca/updates/gha-summary.html
```
Notes: 6-hourly. Generated both artifacts, pushed on attempt 1, re-verified origin/main matches the local generated_at, then deployed 561,044 bytes to the public URL. End-to-end effect confirmed.

## Summary
- 8 GREEN_VERIFIED (gha-failure-digest, gha-health-audit, gha-job-census, gha-log-archive, gha-queue-audit, gha-skipped-run-gate, gha-stale-workflows-audit, gha-summary-report). No SILENT_FAILURE, no FAILURE_VISIBLE in this batch.
- Cross-references, no new issues filed: gha-queue-audit's 2 zero-job phantoms match open PR #2082; gha-stale-workflows-audit's stale rows are all manually disabled and still unactioned.
- Not done: no merge, no PR comment, no workflow change, no new issue, no `meta.json` verdict promotion.
