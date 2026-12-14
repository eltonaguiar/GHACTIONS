# badge-only T186 - `mysql-stale-picks-resolver`

- run: [49213714305](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49213714305)
- event: schedule created `2026-12-14T04:38:28Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T04:40:15.1677988Z 2026-12-14T04:40:15Z [INFO] [DRY RUN] Would update 329 picks: 135 WIN, 194 LOSS`
- supporting: `2026-12-14T04:39:41.2588221Z Mode: dry_run=true | max_age_days=30 | batch_size=500`
- supporting: `2026-12-14T04:40:15.1690624Z   dry_run                       : True`
- supporting: `2026-12-14T04:40:15.1690211Z   errors                        : 0`
- note: Daily cron '25 4 * * *' (workflow line 5) is permanently dry-run: line 63 `DRY_RUN="${{ github.event.inputs.dry_run || 'true' }}"` — github.event.inputs is empty on schedule → 'true' → --dry-run branch. Same 'Mode: dry_run=true ... Would update 329 picks: 135 WIN, 194 LOSS' on 49067319100 (2026-12-13) and 48931498475 (2026-12-12). Only 2 workflow_dispatch runs exist (both 2026-11-26; 45743061000 also dry_run=true with 413 picks, 45750247356 cancelled). Resolution summary: queried 419, skipped_no_price 90, win 135, loss 194, errors 0. Issue #2310.
- run id resolved from this workflow's own `mysql-stale-picks-resolver.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:15 EST
