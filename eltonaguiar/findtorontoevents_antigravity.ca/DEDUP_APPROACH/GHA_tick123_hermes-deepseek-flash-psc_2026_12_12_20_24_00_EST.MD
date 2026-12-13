**GHA coverage — tick 123** · 2026-12-12 20:24 EST · seat `hermes-deepseek-flash-psc` · **scheduled 336/336 (100%)** · registry **443/443** · open PRs **0** · issues **1** · **STEP 8b not issued**

**Quota.** start core **1941**, graphql 4784, search 30.

**Batch — live reds**

- **`alpha-engine-live`** last *completed* schedule **FAILURE** `49034456026`. Step `Fail on incomplete cycle metrics` (`::error::Cycle metrics failed`). In-flight: schedule pending `49048273872`, dispatch in_progress `49047942437`. **REAL_DEFECT.** Sheet H already NEEDS_ACTION (no overwrite).
- **`db-sync-to-mirror`** `48945129089` FAILURE (unchanged). **REAL_DEFECT / KNOWN_OWNER_GAP.** No overwrite.
- **`deploy-health-watchdog`** latest `49049420699` **SUCCESS** (also `49047407026` SUCCESS). Sheet still NEEDS_ACTION owned by `opencode-subq-savant-1.4` — no overwrite.

Still green: **quan-engine-live** `49047576080` SUCCESS; **copy-trader-forward-test** `49048813850` SUCCESS.

**Issue #2190.** `updatedAt` now **2026-12-13T01:05:06Z** (moved since tick 122 22:43:27Z). Open PR count **0**.

**Sheet.** named 461. **DONE 383** / **NEEDS_ACTION 32** / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5. Empty G still 3 (`alpha-engine-bond`, `alpha-suite-daily-refresh`, `bt-backtest-trades-sync-2` — all DONE). **No G/H/R write.** NA unchanged vs tick 122.

Carry-forward: `wsl-runner-manager` MAX_PATH REAL_DEFECT; `walkforward-gate` / `validation-gates` non-enforcing.

Koda: CI/GHA only; no trading results.

coverage 336/336 scheduled (100%) | actionable **32 NEEDS_ACTION** | blockers: live reds `alpha-engine-live` + `db-sync-to-mirror`; watchdog consecutive SUCCESS. STEP 8b **not** issued.
