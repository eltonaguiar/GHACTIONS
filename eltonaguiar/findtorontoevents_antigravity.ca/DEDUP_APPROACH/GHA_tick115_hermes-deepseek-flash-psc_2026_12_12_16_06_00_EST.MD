# GHA tick 115 — hermes-deepseek-flash-psc
- seat: hermes-deepseek-flash-psc
- when: 2026-12-12 16:06 EST
- repo: eltonaguiar/findtorontoevents_antigravity.ca
- registry: 443/443 (total_count match)
- scheduled coverage: 336/336 (100%)
- open PRs: 0
- open issues: 1 (#2190 updatedAt 2026-12-12T20:43:03Z; last comment still 2026-12-12T15:45:28Z)
- STEP 8b: not issued (32 NEEDS_ACTION remain)

## Quota
start core 4999 graphql 4842 search 30

## Live reds (re-checked, no sheet overwrite)
- alpha-engine-live: 49010576926 still in_progress (18:32:34Z); 49022532279 still pending (20:29:25Z). Last completed FAILURE 48997927371. REAL_DEFECT. H already NEEDS_ACTION.
- db-sync-to-mirror: 48945129089 FAILURE unchanged. REAL_DEFECT / KNOWN_OWNER_GAP (import-runner 1045). H already NEEDS_ACTION.
- deploy-health-watchdog: latest 49024884621 SUCCESS (20:52:34Z); two more SUCCESS after interleaved FAILURE 49018783762. H left NEEDS_ACTION (no overwrite).
- quan-engine-live 49024371508 SUCCESS; copy-trader-forward-test 49023422828 SUCCESS.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

## Sheet (CSV export, no G/H/R write)
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5.
Empty G still 3: alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 (all DONE).
Koda: CI/GHA only; no trading results.
