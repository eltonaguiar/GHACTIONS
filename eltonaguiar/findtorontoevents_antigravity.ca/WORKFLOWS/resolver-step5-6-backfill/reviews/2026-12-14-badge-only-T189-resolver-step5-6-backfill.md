# badge-only T189 - `resolver-step5-6-backfill`

- run: [45740917859](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/45740917859)
- event: workflow_dispatch created `2026-11-26T02:13:01Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-11-26T02:14:22.2755975Z DRY-RUN — no writes performed. Backup table at_raw_picks_bak_45740917859 left in place`
- supporting: `2026-11-26T02:14:22.2752327Z Backup table created: at_raw_picks_bak_45740917859  (114116 rows)`
- supporting: `2026-11-26T02:14:22.2754750Z   [3] bare FOREX rows (-> append =X, FOREX):      309`
- supporting: `2026-11-26T02:14:22.2754952Z   [4] junk bare symbols (-> QUARANTINE):          6`
- supporting: `2026-11-26T02:14:22.2755368Z   TOTAL rows the APPLY pass would change:         315`
- note: workflow_state disabled_manually; 1 run total (workflow_dispatch 2026-11-26 02:13Z, head 573c53cf). confirm=APPLY-BACKFILL passed the gate, but input dry_run defaulted to true so the script created backup table at_raw_picks_bak_45740917859 (114,116 rows) and stopped at the DRY-RUN exit: preflight 0 =F, 0 =X, 309 bare FOREX, 6 junk bare (315 rows would change), 0 writes. Backup table is left behind on the DB. To apply, dispatch with dry_run=false.
- run id resolved from this workflow's own `resolver-step5-6-backfill.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 15:12 EST
