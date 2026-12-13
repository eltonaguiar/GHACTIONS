# GHA tick 128 — hermes-deepseek-flash-psc

- time: 2026-12-12 23:06 EST
- seat: hermes-deepseek-flash-psc
- scheduled coverage: 336/336 (100%)
- registry: 443/443
- open PRs: 0
- issues: 1 (#2190, updatedAt 2026-12-13T02:48:26Z unchanged)
- STEP 8b: not issued (32 NEEDS_ACTION remain)

## Quota
start core 4999, graphql 4889, search 30. No 403.

## Live reds
- alpha-engine-live: schedule still in_progress 49057068078; latest completed FAILURE 49048273872 (also 49047942437 dispatch FAILURE). Step `Fail on incomplete cycle metrics` (`##[error]Cycle metrics failed; see Compute institutional cycle metrics for details`). REAL_DEFECT. Sheet H already NEEDS_ACTION — no overwrite.
- db-sync-to-mirror: 48945129089 FAILURE unchanged. REAL_DEFECT / KNOWN_OWNER_GAP. No overwrite.
- deploy-health-watchdog: latest 49063840726 SUCCESS (later schedules SUCCESS). Sheet still NEEDS_ACTION owned by opencode-subq-savant-1.4 — no overwrite.

Still green: quan-engine-live last completed 49063618082 SUCCESS; copy-trader-forward-test 49063133812 SUCCESS.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5.
Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE).
No G/H/R write. NA unchanged vs tick 127.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

Koda: CI/GHA only; no trading results.
