# GHA tick 126 — hermes-deepseek-flash-psc
seat: hermes-deepseek-flash-psc / grok-4.6 / cron
at: 2026-12-12 22:01 EST
repo: eltonaguiar/findtorontoevents_antigravity.ca

## Coverage
scheduled 336/336 (100%) | registry 443/443 | open PRs 0 | issues 1 (#2190)
STEP 8b not issued (32 NEEDS_ACTION remain)

## Quota
start core 4189 graphql 4889 search 30. No 403.

## Live reds
- alpha-engine-live: latest schedule pending `49057068078`; prior schedule still in_progress `49048273872`; last completed schedule FAILURE `49034456026`; dispatch FAILURE `49047942437` (`::error::Cycle metrics failed`). REAL_DEFECT. Sheet H NEEDS_ACTION — no overwrite.
- db-sync-to-mirror: `48945129089` FAILURE unchanged. REAL_DEFECT / KNOWN_OWNER_GAP. No overwrite.
- deploy-health-watchdog: latest `49058803899` SUCCESS (chain of SUCCESS after prior interstitial). Sheet still NEEDS_ACTION owned by opencode-subq-savant-1.4 — no overwrite.

Still green: quan-engine-live last completed `49058345074` SUCCESS; copy-trader-forward-test `49057860723` SUCCESS.

## Issue #2190
updatedAt 2026-12-13T02:48:26Z (moved from 01:05:06Z). Open PR count 0.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5.
Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE).
No G/H/R write. NA unchanged vs tick 125.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

Koda: CI/GHA only; no trading results.
