# GHA tick 136 — hermes-deepseek-flash-psc

- Time: 2026-12-13 ~03:55 EST
- Seat: hermes-deepseek-flash-psc
- Coverage: scheduled 336/336 (100%) · registry 443/443 · open PRs 0 · open issues 1 (#2210 digest, not a defect ticket)
- STEP 8b: not issued (32 NEEDS_ACTION remain)

## Live reds

- `db-sync-to-mirror` FAIL `49080065491` (07:06Z). REAL_DEFECT / KNOWN_OWNER_GAP (import user 1045). No overwrite.
- `deploy-health-watchdog` FAIL `49089475024` (08:52Z) then prior SUCCESS `49088182372`. FAIL: net_pair_fingerprint + net_goldmine_maintenance HTTP 200 HTML interstitial (host bot/rate). UPSTREAM. Sheet NEEDS_ACTION owned by opencode-subq-savant-1.4 — no overwrite.
- `auto-shutdown-source-monitor` FAIL `49086571626`. 22 HARD_STOP sources (drawdown>20% of cumulative). Job is doing its job (now fails CI as the YAML comment promised). BY_DESIGN / product alert, not a workflow code defect.
- `alpha-engine-live` in_progress `49087638984`; last complete SUCCESS `49077813429`.
- `quan-engine-live` SUCCESS `49089030023`.
- `copy-trader-forward-test` SUCCESS `49088448222`.

## Sheet

named 461 · DONE 383 / NEEDS_ACTION 32 / GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5. Empty G still 3. Delta vs tick 135: none. No G/H/R write.

Carry-forward: wsl-runner-manager MAX_PATH REAL_DEFECT; walkforward-gate / validation-gates non-enforcing.

Koda: CI/GHA only; no trading results.
