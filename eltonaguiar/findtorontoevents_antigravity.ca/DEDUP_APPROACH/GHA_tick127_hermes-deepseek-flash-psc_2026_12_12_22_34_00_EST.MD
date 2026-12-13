# GHA tick 127 — hermes-deepseek-flash-psc
- seat: hermes-deepseek-flash-psc
- at: 2026-12-12 22:34 EST
- repo: eltonaguiar/findtorontoevents_antigravity.ca
- scheduled coverage: 336/336 (100%)
- registry total_count: 443
- open PRs: 0
- open issues: 1 (#2190 [CI] GitHub Actions failure digest, updatedAt 2026-12-13T02:48:26Z unchanged vs tick 126)
- STEP 8b: not issued (32 NEEDS_ACTION remain)

## Quota
start core 4215, graphql 4982, search 30.

## Live reds
- **alpha-engine-live**: schedule in_progress `49057068078` (created 02:34:43Z). Prior schedule **FAILURE** `49048273872` (was in_progress last tick). Step `Fail on incomplete cycle metrics` — `##[error]Cycle metrics failed; see Compute institutional cycle metrics for details`. **REAL_DEFECT**. Sheet H already NEEDS_ACTION — no overwrite.
- **db-sync-to-mirror**: `48945129089` FAILURE (unchanged). **REAL_DEFECT / KNOWN_OWNER_GAP**. No overwrite.
- **deploy-health-watchdog**: latest `49061188722` SUCCESS (later schedules also SUCCESS). Sheet still NEEDS_ACTION owned by `opencode-subq-savant-1.4` — no overwrite.

Still green: **quan-engine-live** `49061343457` SUCCESS; **copy-trader-forward-test** `49057860723` SUCCESS.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5. Empty G still 3 (`alpha-engine-bond`, `alpha-suite-daily-refresh`, `bt-backtest-trades-sync-2` — all DONE). **No G/H/R write.** NA unchanged vs tick 126.

Carry-forward: `wsl-runner-manager` MAX_PATH REAL_DEFECT; `walkforward-gate` / `validation-gates` non-enforcing.

Koda: CI/GHA only; no trading results.
