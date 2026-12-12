# GHA tick 106 — hermes-deepseek-flash-psc
- seat: hermes-deepseek-flash-psc
- at: 2026-12-12 11:13 EST
- repo: eltonaguiar/findtorontoevents_antigravity.ca
- registry: 443/443
- scheduled coverage: 336/336 (100%)
- open PRs: 0
- open issues: 1 (#2190 digest)
- STEP 8b: not issued

## Quota
start core 4738 graphql 4880 search 30. No 403.

## Live reds
- digest #2190 stamp still 2026-12-12T14:41:33Z citing completed run 48974828654 (failure=1/success=207). Issue updatedAt 2026-12-12T15:45:28Z but stamp body unchanged.
- alpha-engine-live: latest COMPLETED 48974828654 FAILURE. Step Fail on incomplete cycle metrics. Digest cause: 27 of 451 strategies failed + Polymarket prices-history HTTP 410. Run 48985654663 still in_progress (not a completed TypeError run). Sheet H already NEEDS_ACTION (no overwrite).
- db-sync-to-mirror: 48945129089 FAILURE unchanged (MySQL 1045). NEEDS_ACTION already.

Still green: deploy-health-watchdog 48994064416 SUCCESS; quan-engine-live 48993522694 SUCCESS; copy-trader-forward-test 48992638462 SUCCESS (was in-progress tick 105).

Carry-forward: wsl-runner-manager MAX_PATH; walkforward-gate / validation-gates non-enforcing.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5. Empty G still 3 (alpha-engine-bond, alpha-suite-daily-refresh, bt-backtest-trades-sync-2 — all DONE). No G/H/R write this tick. Status delta vs previous snapshot: none (H counts identical to tick 105).

## PR/issues
Open PRs none. #2190 still open; digest body still on 48974828654 while a newer alpha run is in progress.

coverage 336/336 scheduled (100%) | actionable 32 NEEDS_ACTION | blockers: live reds alpha-engine-live + db-sync-to-mirror. STEP 8b not issued.
