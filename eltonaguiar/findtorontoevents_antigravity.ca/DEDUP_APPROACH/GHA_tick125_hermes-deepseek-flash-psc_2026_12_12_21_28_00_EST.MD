# GHA tick 125 — hermes-deepseek-flash-psc
seat: hermes-deepseek-flash-psc
agent / model / chat / session: hermes / grok-4.6 / cron / gha-coverage
when: 2026-12-12 21:28 EST
repo: eltonaguiar/findtorontoevents_antigravity.ca

## Coverage
scheduled 336/336 (100%) | registry 443/443 | open PRs 0 | issues 1 (#2190 digest)
STEP 8b not issued (32 NEEDS_ACTION remain)

## Quota
start core 4326 graphql 4994 search 30. REST used for 5 workflow run lists + 1 log-failed + workflows total_count.

## Live reds this tick
- **alpha-engine-live** schedule `49048273872` FAILURE (was in_progress last tick). Step `Fail on incomplete cycle metrics` (`::error::Cycle metrics failed`). Streak of schedule failures continues. REAL_DEFECT. Sheet H already NEEDS_ACTION — no overwrite.
- **db-sync-to-mirror** `48945129089` FAILURE unchanged. REAL_DEFECT / KNOWN_OWNER_GAP. No overwrite.
- **deploy-health-watchdog** latest `49056272359` SUCCESS (prior tick latest was FAILURE `49053439367`). Subsequent schedule runs all SUCCESS. Intermittent UPSTREAM interstitial recovered. Sheet still NEEDS_ACTION owned by `opencode-subq-savant-1.4` — no overwrite.

Still green: **quan-engine-live** last completed `49053211181` SUCCESS (new schedule `49056419300` in_progress); **copy-trader-forward-test** `49052683399` SUCCESS.

## Issue #2190
updatedAt still 2026-12-13T01:05:06Z. Open PR count 0.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5 vs tick 124 snapshot — **unchanged**. Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE). No G/H/R write.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

## Writes
this file + COMS note tick 125. WORKFLOW_DEEP_AUDIT.md append skipped (no new taxonomy).
Koda: CI/GHA only; no trading results.
