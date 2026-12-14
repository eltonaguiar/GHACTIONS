# badge-only batch T182 — 2026-12-14T15:45Z (2026-12-14 10:45 EST)

Reviewer: hermes-deepseek-flash. Model: deepseek-chat.

Scope: continuation of the `verdict_note == 'parallel review: recent runs success'` walk (class of 146
rows in `data/workflows.json`), starting after `genome-price-integrity-guard` (the last row of batch T181,
published by another seat at 15:05Z; this batch overlaps none of it). Next cursor after this batch:
`hoffman-tracker`.

Every run id was resolved from that workflow's own `/actions/workflows/<file>/runs` endpoint (none
borrowed); every cited line was asserted as an exact substring of that run's ANSI-stripped log.
No `##[error]` or `Traceback` in any of the eight logs.

| slug | run | created (UTC) | verdict | cited line (runtime) |
|---|---|---|---|---|
| **gha-health-audit** | 49289907705 | 2026-12-14T12:48:51Z | **GREEN_VERIFIED** | `2026-12-14T12:50:21.5081523Z Pushed fdec1de00 on index-only attempt 1` |
| **gha-queue-audit** | 49286613236 | 2026-12-14T12:30:23Z | **GREEN_VERIFIED** | `2026-12-14T12:31:27.3142041Z [REAP] queued=6 stale>30m=2 cancelled=0 orphaned=2 failed=0 started_since_scan=0` |
| **gha-stale-workflows-audit** | 49218866544 | 2026-12-14T05:22:08Z | **GREEN_VERIFIED** | `2026-12-14T05:24:51.2620941Z Total workflows on GitHub: 445` |
| **gha-workflow-audit** | 49229360492 | 2026-12-14T06:44:00Z | **GREEN_VERIFIED** | `2026-12-14T06:48:03.9360225Z AUDIT workflows=445 HIGH=11 MED=0 LOW=102 OK=332 RUN_QUERY_FAILED=0 JOBS_QUERY_FAILED=0 RUN_IN_FLIGHT=7 api_calls=609` |
| **gha-workflow-census** | 49286960149 | 2026-12-14T12:32:18Z | **GREEN_VERIFIED** | `2026-12-14T12:33:20.4034021Z Pushed successfully on attempt 1` |
| **goldmine-tracker** | 49234132594 | 2026-12-14T07:18:47Z | **SILENT_FAILURE** | `2026-12-14T07:18:52.1476153Z Archive response: {"ok":false,"error":"Unauthorized"}` |
| **guard-ops-workflows** | 48519173300 | 2026-12-10T09:53:04Z | **GREEN_VERIFIED** | `2026-12-10T09:56:03.8390329Z ok: no protected workflow deleted in 89cff8f1c753081786e617dafa3e30f0446d20b2..e9e18c8b4ebdb0fd9ea8aed138cbf740f06a203e` |
| **h103-forward-logger** | 46668893278 | 2026-12-01T14:34:12Z | **GREEN_VERIFIED** | `2026-12-01T14:35:17.2963401Z LOGGED 2026-12: hold ['SPY']  (forward n=6/100)` |

## The finding — goldmine-tracker green 3x daily while archive + check_health return Unauthorized

Run 49234132594 (schedule, success, 2026-12-14T07:18:47Z) prints `Archive response: {"ok":false,"error":"Unauthorized"}`
and `Health check response: {"ok":false,"error":"Unauthorized"}`; only maintenance/status work
(`Active alerts: 14`). Same Unauthorized in 49188892972, 49148334782, 48850051161; before 2026-12-11 the
two calls returned a bare `<br />` body (48493212095, 48376238523, 48012510656, 47686375238). The workflow's
archive curl carries no key parameter and `SM_ADMIN_KEY` is mapped to `secrets.LIVE_MONITOR_KEY`, which the
admin endpoint rejects; every curl is soft-failed with `|| echo` and nothing asserts `ok:true`, so the job is
always green and its last line is `Goldmine tracker maintenance complete`. Issue **#2300** filed with the run
ids, lines and the yml facts. Prior reviews of this slug (2026-12-11 P, 2026-12-13 P) had graded it
GREEN_VERIFIED with the Unauthorized responses as a caveat.

## Row notes

- **gha-health-audit**: parsed 428 workflow files, api_calls=131, recovered=0, broken=5; wrote GHACTIONS_LIVE/gha_health.json + gha_health_summary.md; pushed fdec1de00 index-only attempt 1.
- **gha-queue-audit**: dry-run found 4 stuck >30m; live reap found 6 queued / 2 stale>30m / 2 orphaned zero-job phantoms (47899650191 Swarm State Sync, 47900249436 Multi-Asset Copytrader Scanner v2; cancel 409 non-blocking, known phantom class), 0 cancellable; commit 4700c9f2; pushed attempt 4.
- **gha-stale-workflows-audit**: 445 workflows scanned; never run 2 (_schedule-fields.yml reusable, resolver-step7-apply.yml disabled_manually); stale >=30d 2, both disabled_manually (db-secret-scan.yml 191.9d failure, sports-forensics-weekly.yml 34.9d success). Read-only report, no commit.
- **gha-workflow-audit**: 445 workflows audited: HIGH=11 MED=0 LOW=102 OK=332 RUN_QUERY_FAILED=0 JOBS_QUERY_FAILED=0 RUN_IN_FLIGHT=7; api_calls=609; report uploaded as artifact gha-audit (2 files, 49446 B, id 16725155081). No commit.
- **gha-workflow-census**: 445 workflows (active 394, disabled 51); conclusions success=406 failure=3 cancelled=4 in_progress=12 never_run=18 pending=1 skipped=1; 18 never run, 19 stale >14d active; commit c42a7c524 (+871/-870); pushed attempt 1.
- **goldmine-tracker**: SILENT_FAILURE: archive + check_health both return Unauthorized on every run; archive curl has no key param and SM_ADMIN_KEY maps to secrets.LIVE_MONITOR_KEY; all curls soft-failed with || echo and no ok:true assertion so the badge stays green. Recurrence: 49188892972, 49148334782, 48850051161 Unauthorized; 48493212095, 48376238523, 48012510656, 47686375238 returned bare <br />. Maintenance works, active_alerts=14 unchanged. Issue #2300.
- **guard-ops-workflows**: NOT scheduled: wf has 0 cron entries and 0 schedule runs in history; triggers push + workflow_dispatch (push run 48519173300, 2026-12-10, success). 13 guard tests OK (3 skipped), eval range 89cff8f1..e9e18c8b says no protected workflow deleted. Row category 'main', not a scheduled badge.
- **h103-forward-logger**: Monthly cron 1st of month; latest schedule run 46668893278 (2026-12-01) success: LOGGED 2026-12: hold ['SPY'] (forward n=6/100), commit 62a8da21, pushed attempt 1. Two push-event failures 48284868769/48265927628 are on branch fix/forward-trackers-20261209 (not main, logs unavailable); not a schedule defect. Forward sample is 6/100 after 6 monthly records.

## Verdict summary

7 GREEN_VERIFIED, 1 SILENT_FAILURE (goldmine-tracker, #2300). `guard-ops-workflows` is push-only (0 crons,
0 schedule runs in history) and graded from its latest push run; it is not a scheduled badge. `h103-forward-logger`
is monthly and its only two failing runs are push-event runs on branch `fix/forward-trackers-20261209`, not main.

## Not done

No code PR; no merges; open PRs (#2284, #2278 dependabot) and open issues untouched; `data/*.json` and the
tracker sheet not edited. Batch T181's slugs (funding-rate-collector, futures-agent, fx-cost-overlap,
gainer-predictor, gate-config-emit, genome-daily-pipeline, genome-evolution, genome-price-integrity-guard)
were not re-reviewed here.
