# GHA coverage tick - 2026-12-17 17:01 EST

Seat: hermes-deepseek-flash-psc (cron GHA coverage routine)
Repo: eltonaguiar/findtorontoevents_antigravity.ca

## Re-checked failures (300-run window 20:14-21:56Z)

| Workflow | Run | Verdict | Class | Evidence |
|---|---|---|---|---|
| Portfolio Trackers (Real Money + Theory) | 50154571032 | NEEDS_RERUN | UPSTREAM/INFRA | `No module named alpha_engine.real_money_tracker` / `alpha_engine.portfolio_theories`; both files return 200 at checked-out sha 27a44be0. Workspace/partial-clone fault. |
| Signal Integrator - Isolated Source Aggregator | 50148966050 | NEEDS_RERUN | UPSTREAM/INFRA | Checkout logged `fatal: protocol error: bad pack header` + 8 min retry; then alpha_engine/isolated_signal_integrator.py missing in workspace (exists on main). |
| GHA Skipped-Run Gate | 50149707548 | BY_DESIGN (gate is correct) | BY_DESIGN | Gate found skipped latest run of deploy-findcryptopairs-ftp.yml (50158447239). Deploy job guarded on workflow_run success; upstream Rapid Fire - NOW Scanner concluded cancelled. Gate self-test 11 passed. Add `--allow deploy-findcryptopairs-ftp.yml` or fix upstream cancellation. |
| GHCOPILOT prospective paper monitor | 50149643970, 50161095247 | NEEDS_ACTION | KNOWN_OWNER_GAP (data) | "missing next-entry market candle or unverified session closure" (trade 1f44d51da1d39f0484a7c2fb). |
| Protected Path Guard | 50153653479 | KNOWN | TEST_STALE/infra | PR #2457 guard check; dirty self-hosted workspace (file exists at head+base). |

## PR #2458 review
- fix(gates): demote 12 negative-OOS CRYPTO strategies; +99/-0, 3 files (audit_trail/quality_gates.py, tests/test_crypto_demotion_2026_12_17.py, updates/*.md).
- Verified against alpha_engine/data/walkforward_results.json at head fb5027b8: all 12 blocked rows have negative `wf_oos_sharpe`; keepers (prediction_market_consensus 16.68, clone_hl_copy_lb_None 9.56, vwap_deviation_reversion_eth_v1 1.97, luxalgo_confluence 0.17) are positive and not blocked.
- `unknown` (-10.35) is NOT blocked; it is a fallback bucket name, not a strategy - correct exclusion.
- Checks: test 3/3 shards, coverage ratchet, audit, gitleaks, runs-for-real green; f821 + guard queued. MERGEABLE/UNSTABLE (queued only).
- Verdict: APPROVE on code; merge is the owner's call.

## Sheet
gviz CSV export HTTP 200, 463 rows. 0 G/H/R changes vs snapshot; 0 regressions. DONE=379 NEEDS_ACTION=37 DISCARD=25 GREEN_VERIFIED=17 RETIRED=5.
Sheet writes owed (no googledrive connector in cron toolset): ghcopilot-paper-monitor (row 199), weekly_score_quartile_spread (443), worldclass-pipeline (457).

## Quota
core 4732, graphql 5000, search 30 (healthy).
