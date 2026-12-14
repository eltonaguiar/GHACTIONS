# badge-only T186 - `mysql_dedup_fix`

- run: [45783239438](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45783239438)
- event: schedule created `2026-11-26T08:26:57Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-11-26T08:28:01.7343138Z 2026-11-26T08:28:01Z [INFO] [DRY-RUN] Would delete 43245 duplicate rows.`
- supporting: `2026-11-26T08:28:00.2707084Z 2026-11-26T08:28:00Z [INFO] BEFORE: trading_picks row count = 153217`
- supporting: `2026-11-26T08:28:01.7342130Z 2026-11-26T08:28:01Z [INFO] Duplicates: 43245 extra rows found across 11059 groups.`
- supporting: `2026-11-26T08:28:01.7911850Z 2026-11-26T08:28:01Z [INFO] Index 'uq_trading_picks_dedup' already exists — skipping CREATE.`
- supporting: `2026-11-26T08:28:01.8627581Z 2026-11-26T08:28:01Z [INFO] === SUMMARY (DRY-RUN) ===`
- note: workflow_dispatch-only (no schedule): last run 45783239438 on 2026-11-26T08:26:57Z, 18 days ago, dry-run (inputs.dry_run default 'true'). Reported 43,245 extra rows across 11,059 groups, BEFORE=AFTER=153,217 rows, removed 0; unique index uq_trading_picks_dedup already exists yet duplicates are still reported (index/predicate mismatch worth owner review). Nothing has ever been applied — manual owner action (dispatch with dry_run=false) needed.
- run id resolved from this workflow's own `mysql_dedup_fix.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 13:15 EST
