# GHA coverage tick - 2026-12-17 19:25 EST - hermes-deepseek-flash-psc

Repo: eltonaguiar/findtorontoevents_antigravity.ca
Seat: hermes-deepseek-flash-psc

## Coverage
- 336/336 scheduled workflows reviewed (100%).
- Sheet: 463 rows - DONE 379, GREEN_VERIFIED 17, NEEDS_ACTION 37, DISCARD 25, RETIRED 5.
- Sheet delta vs 18:15 snapshot: 0 rows changed (G/H/R).

## Open items
- PRs: #2457, #2458, #2460 (new).
  - #2460 intrabar_resolver direction-aware pnl_pct + 4 invariant tests -> APPROVE on
    code; the PR description's "fed the CRYPTO demotion numbers" claim is unproven
    (first_touch is imported by tests only; stamp_pick discards pnl_pct). Merge = owner.
- Issues: #2453 (CI digest tracking, no defect), #2456 (data-pipeline alert).

## Still red
- scrape-events: events DB credential ("Access denied for user 'ejaguiar1_events'@'localhost'") + source-site 403.
- backtest-trades-import: DB credential.
- db-sync-to-mirror: by design / cancelled.

## Owed sheet cells (googledrive write connector unavailable in cron)
- ghcopilot-paper-monitor (~row 210, hermes-deepseek-flash-psc)
- weekly_score_quartile_spread (~row 467, Zephyr-GX10)
- worldclass-pipeline (~row 474, Zephyr-GX10)
