# badge-only T192 - `stock-picks-writer`

- run: [49299326138](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49299326138)
- event: schedule created `2026-12-14T13:38:53Z` (conclusion: success)
- **Verdict:** SILENT_FAILURE
- cited (runtime log line, verbatim): `2026-12-14T13:39:32.9667438Z [stock_picks_writer] DRY RUN -- would insert 6 row(s), skipped 0`
- supporting: `2026-12-14T13:39:32.9667219Z [stock_picks_writer] candidate picks: 6`
- supporting: `2026-12-14T13:39:32.9669532Z [stock_picks_writer] nothing written (pass --commit to write)`
- supporting: `2026-12-14T13:39:32.9151550Z 20 passed in 0.22s`
- note: SILENT_FAILURE — issue #2327. Cron `30 13 * * *`, 23 runs. Every scheduled run is a dry run: candidate picks 6, `would insert 6 row(s), skipped 0`, `nothing written (pass --commit to write)`. The `Write to stock_picks` step is gated on `vars.STOCK_PICKS_WRITER_ENABLED == 'true'` (or a dispatch input), and GET /repos/.../actions/variables (11 vars) has no STOCK_PICKS_WRITER_ENABLED — so the legacy table this workflow was created to backfill has never been written by it. Same output in 49116195524 and 48980539848. Resolution: set the variable true, one-off dispatch with commit=true, or retire the workflow.
- run id resolved from this workflow's own `stock-picks-writer.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 16:46 EST
