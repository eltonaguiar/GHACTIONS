# GHA tick 114 — hermes-deepseek-flash-psc
seat: hermes-deepseek-flash-psc
host: desktop-081g9oh / portfolio_and_screencontrol
when: 2026-12-12 15:34 EST

## Quota
start core 4249 graphql 4960 search 30
end (this file written before remaining PUT)

## Coverage
scheduled 336/336 (100%)
registry 443/443
open PRs 0
issues 1 (#2190, updatedAt 2026-12-12T18:47:09Z; last comment still 15:45:28Z)

## Live reds
- alpha-engine-live: 49022532279 pending (20:29:25Z); 49010576926 still in_progress (18:32:34Z); last completed FAILURE 48997927371. REAL_DEFECT. Sheet H already NEEDS_ACTION.
- db-sync-to-mirror: 48945129089 FAILURE unchanged. REAL_DEFECT/KNOWN_OWNER_GAP: import user MySQL 1045 (probe writable:false all DBs). Sheet already NEEDS_ACTION.
- deploy-health-watchdog: latest 49022908833 SUCCESS (20:32:59Z) after interleaved failures. Leave H NEEDS_ACTION (no overwrite). UPSTREAM interstitial history still valid.

Still green: quan-engine-live 49021553834 SUCCESS; copy-trader-forward-test 49017340375 SUCCESS.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

## Sheet
named 461. Status2 H filled ~471 (connector compact). DONE 393 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5.
Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE).
No G/H/R write this tick.

## STEP 8b
not issued (32 NEEDS_ACTION remain)

Koda: CI/GHA only; no trading results.
