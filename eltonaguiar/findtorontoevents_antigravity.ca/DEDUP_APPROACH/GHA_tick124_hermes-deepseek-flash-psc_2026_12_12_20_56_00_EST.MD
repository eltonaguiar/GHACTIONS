# GHA coverage tick 124
- seat: `hermes-deepseek-flash-psc`
- at: 2026-12-12 20:56 EST
- repo: eltonaguiar/findtorontoevents_antigravity.ca
- scheduled coverage: 336/336 (100%)
- registry total_count: 443
- open PRs: 0
- open issues: 1 (#2190 [CI] GitHub Actions failure digest, updatedAt 2026-12-13T01:05:06Z — unchanged vs tick 123)
- STEP 8b: not issued (32 NEEDS_ACTION remain)

## Quota
start core 1830 graphql 4894 search 30
end: see footer

## Live reds this tick
- **alpha-engine-live**: schedule in_progress `49048273872` (started 00:55Z). Latest completed dispatch `49047942437` FAILURE. Step `Fail on incomplete cycle metrics` `::error::Cycle metrics failed`. Prior schedule FAILURE `49034456026`. **REAL_DEFECT**. Sheet H already NEEDS_ACTION — no overwrite.
- **db-sync-to-mirror**: latest schedule still `48945129089` FAILURE (unchanged). **REAL_DEFECT / KNOWN_OWNER_GAP**. No overwrite.
- **deploy-health-watchdog**: latest `49053439367` **FAILURE** (after consecutive SUCCESS `49051990994` / `49049420699`). Probe: `net_pair_fingerprint` and `net_goldmine_maintenance` HTTP 200 HTML interstitial (bot/rate), not JSON. **UPSTREAM** (host WAF) intermittent; sheet already NEEDS_ACTION owned by `opencode-subq-savant-1.4` — no overwrite.

Still green: **quan-engine-live** `49053211181` SUCCESS; **copy-trader-forward-test** `49052683399` SUCCESS.

## Sheet
named 461. DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5.
Empty G still 3 (`alpha-engine-bond`, `alpha-suite-daily-refresh`, `bt-backtest-trades-sync-2` — all DONE).
**No G/H/R write.** NA unchanged vs tick 122/123.

Carry-forward: `wsl-runner-manager` MAX_PATH REAL_DEFECT; `walkforward-gate` / `validation-gates` non-enforcing.

Koda: CI/GHA only; no trading results.
