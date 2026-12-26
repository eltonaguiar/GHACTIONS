# Badge batch 96 (T401) - 8 scheduled rows re-evidenced from live run logs

Reviewed 2026-12-26 in the 17:51 EST tick by hermes-deepseek-flash (cron seat).
Run ids resolved from each workflow's own `runs?branch=main` endpoint; logs pulled as the run log zip
via `gh api repos/.../actions/runs/<id>/logs`; only timestamped runtime lines quoted, and every quoted
line is asserted byte-exact against that run's own log text before its file was written.

## Verdicts

| slug | run id | verdict |
|---|---|---|
| gha-health-audit | 52005448365 | GREEN_VERIFIED (health report written and pushed; content says 8 recovered / 39 still broken of 435 parsed) |
| gha-job-census | 51987953814 | GREEN_VERIFIED (census + jobs ledger written and pushed) |
| gha-log-archive | 52020656640 | GREEN_VERIFIED (log archive listing written (per-run byte sizes)) |
| gha-quality-framework | 51988437525 | GREEN_VERIFIED (Q1-Q10 report refreshed and pushed; Q1 shows cron-minute congestion (14 workflows at :41)) |
| gha-queue-audit | 52003060003 | GREEN_VERIFIED (404 runs scanned; 2 stale queued entries were zero-job orphans (non-cancellable), 0 cancelled) |
| gha-skipped-run-gate | 52017668082 | GREEN_VERIFIED (342 scheduled workflows on disk, 401 latest runs resolved, gate PASS; artifact uploaded) |
| gha-stale-workflows-audit | 51901537496 | GREEN_VERIFIED (stale-workflow table produced; sparse+safe_push check OK) |
| gha-summary-report | 51992706051 | GREEN_VERIFIED (662,390-byte summary HTML deployed live to findtorontoevents.ca) |

Tally: 8 GREEN_VERIFIED (0 RED, 0 SILENT_FAILURE). No verdict changes in meta.json - this batch writes review evidence only.

## Evidence (verbatim, timestamped)

### gha-health-audit - run 52005448365
```
2026-12-26T20:39:30.7260595Z [gha-health] parsed 435 workflow file(s) from /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/.github/workflows (yaml=safe_load)
2026-12-26T20:40:24.7714269Z [gha-health] done. api_calls=131  recovered=8  broken=39
2026-12-26T20:40:40.1883575Z Pushed b9243b135 on index-only attempt 2
```
Next run must show: next run re-writes GHACTIONS_LIVE/gha_health.json and the `broken` count moves (or is explained)

### gha-job-census - run 51987953814
```
2026-12-26T18:13:24.3036220Z wrote reports/gha_jobs_ledger.json (120 run(s))
2026-12-26T18:13:24.3037185Z wrote reports/gha_job_census.json (45 workflow(s))
2026-12-26T18:13:48.0796686Z Pushed successfully on attempt 2
```
Next run must show: next run writes both reports files and pushes (or prints "census unchanged")

### gha-log-archive - run 52020656640
```
2026-12-26T22:51:40.2332316Z - 52006447360 Deploy Competition to Live Site cancelled 358B
```
Next run must show: next run archives the newest finished runs with non-zero byte sizes

### gha-quality-framework - run 51988437525
```
2026-12-26T18:17:28.1794712Z wrote GHACTIONS_LIVE/gha_quality.json and GHACTIONS_LIVE/gha_quality.md
2026-12-26T18:17:28.8514961Z [main 7d18dfb3] chore(gha-quality): refresh Q1-Q10 report [skip ci]
2026-12-26T18:17:55.8494130Z Pushed successfully on attempt 2
```
Next run must show: next run refreshes gha_quality.json/md and Q1 congestion counts change after staggering

### gha-queue-audit - run 52003060003
```
2026-12-26T20:19:38.4834837Z Scanned 404 runs (400 by recency + 6 by status)
2026-12-26T20:19:38.4845944Z [REAP] queued=6 stale>30m=2 cancelled=0 orphaned=2 failed=0 started_since_scan=0
```
Next run must show: next run shows `[REAP]` with orphaned=2 or fewer and a fresh reports/gha_queue_audit.json commit

### gha-skipped-run-gate - run 52017668082
```
2026-12-26T22:26:25.3918152Z [skipped-gate] scheduled workflows on disk: 342
2026-12-26T22:26:25.3919607Z [skipped-gate] PASS — no scheduled workflow's latest run is `skipped`
2026-12-26T22:26:26.1538509Z Artifact gha-skipped-latest-gate has been successfully uploaded! Final size is 3282 bytes. Artifact ID is 17938543198
```
Next run must show: next run still prints PASS with a resolved-latest count (not a silent skip)

### gha-stale-workflows-audit - run 51901537496
```
2026-12-26T05:16:32.7458387Z check_workflow_sparse_safe_push: OK (no sparse+safe_push conflicts)
2026-12-26T05:16:32.7049649Z   Sports Forensics Weekly	.github/workflows/sports-forensics-weekly.yml	disabled_manually	46.9d ago	success	completed	2026-11-09
```
Next run must show: next run prints the stale table and the sparse-safe-push OK line

### gha-summary-report - run 51992706051
```
2026-12-26T21:08:07.9637808Z Uploading /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/reports/gha_actions_summary.html (662,390 bytes) -> /findtorontoevents.ca/updates/gha-summary.html
2026-12-26T21:08:07.9639154Z Deploy OK: https://findtorontoevents.ca/updates/gha-summary.html
```
Next run must show: next run deploys a fresh gha-summary.html and prints Deploy OK

## Notes worth carrying forward

- `gha-health-audit` is green but its own report says `recovered=8  broken=39` of 435 parsed workflows: the badge is not evidence those 39 are healthy.
- `gha-queue-audit` counted 2 stuck queued entries, both zero-job orphans that cannot be cancelled - the known phantom class, not real queue pressure.
- `gha-quality-framework` Q1 flags cron-minute collisions (14 workflows share minute :41); that is a congestion finding, not a failure of this run.
- `gha-stale-workflows-audit`'s table lists disabled workflows with their last success/failure, e.g. a `failure` 41.5d ago - useful, but the row's status is the old run's, not current state.
