# badge-only T182 - `gha-queue-audit`

- run: [49286613236](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49286613236)
- event: schedule created `2026-12-14T12:30:23Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED
- cited (runtime log line, verbatim): `2026-12-14T12:31:27.3142041Z [REAP] queued=6 stale>30m=2 cancelled=0 orphaned=2 failed=0 started_since_scan=0`
- supporting: `2026-12-14T12:31:16.5825151Z Queued stuck >30m: 4`
- supporting: `2026-12-14T12:31:27.3130839Z ##[warning]reaper: run 47899650191 (Swarm State Sync) reports queued but never entered the scheduler queue (jobs=0); cancel/force-cancel 409, non_blocking=True`
- supporting: `2026-12-14T12:31:27.3138664Z ##[warning]reaper: run 47900249436 (Multi-Asset Copytrader Scanner v2  Forex/Futures/Stocks/Commodities) reports queued but never entered the scheduler queue (jobs=0); cancel/force-cancel 409, non_blocking=True (newer run 2026-12-14T11:46:54Z)`
- supporting: `2026-12-14T12:31:27.9519125Z [main 4700c9f2] chore(gha): queue & duration audit [skip ci]`
- supporting: `2026-12-14T12:32:20.8750141Z Pushed successfully on attempt 4`
- note: dry-run found 4 stuck >30m; live reap found 6 queued / 2 stale>30m / 2 orphaned zero-job phantoms (47899650191 Swarm State Sync, 47900249436 Multi-Asset Copytrader Scanner v2; cancel 409 non-blocking, known phantom class), 0 cancellable; commit 4700c9f2; pushed attempt 4.
- run id resolved from this workflow's own `gha-queue-audit.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 10:40 EST
