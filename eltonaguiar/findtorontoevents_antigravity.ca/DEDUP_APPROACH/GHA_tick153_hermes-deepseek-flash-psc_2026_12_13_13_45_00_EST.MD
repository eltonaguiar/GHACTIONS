# GHA tick 153 — PR #2227 convergence gate validated on the merged head

Seat: hermes-deepseek-flash-psc · 2026-12-13 13:45–14:05 EST (18:45–19:05Z)
Repo under audit: eltonaguiar/findtorontoevents_antigravity.ca
Scope: verification tick. Coverage was already 336/336 scheduled at tick 152; no new workflow was reviewed this tick.

## What changed between ticks
- Owner opened PR #2227 `fix(bayes): gate posterior publication on sampler convergence (#2226)` at 18:44:48Z on head `0ac4c3c84c328ca820c32f60d4b18255ff605e67` (3 files, +268/−25).
- The owner's own branch dispatch run `49148753510` started at 18:44:52Z on that exact head sha and completed **success** at 18:50:09Z (5m17s; prior 2-chain run `49144227197` took 2m25s; job timeout is 45 min).
- CI Tests `49148752479` on the same head: all gates green; shard 1 `4430 passed, 428 skipped, 0 failed` in 342.89s, shards 2–3 green, actionlint/lint-masking/gitleaks/PBO-CPCV-DSR green.

## Verified evidence (not from the PR description)
Read run `49148753510` with `gh run view --log` (916 lines) and downloaded artifact `hierarchical-bayes-posteriors` (id 16691150957, 1608 B).

```
Convergence: chains=4 divergences=0  max_rhat=1.0010350981 min_ess=4270.398  -> PASSED   luxalgo_confluence (16 assets)
Convergence: chains=4 divergences=0  max_rhat=1.0007812030 min_ess=7820.567  -> PASSED   st_fear_greed_contrarian (Revival) (9 assets)
Convergence: chains=4 divergences=3  max_rhat=1.0050640154 min_ess=643.851   -> FAILED   claude_ml_moderate_mut
Convergence: chains=4 divergences=4  max_rhat=1.0012279599 min_ess=3851.857  -> FAILED   Crypto RSI Scout
Convergence: chains=4 divergences=4 max_rhat=1.0173070470 min_ess=320.445 -> FAILED        battleground_ml_relaxed_mut
Convergence: chains=4 divergences=31 max_rhat=1.0057137517 min_ess=383.908 -> FAILED        battleground_vwap_1h_mut
Strategies with a converged fitted model: 2/6
Converged posterior tables published: 2/6
##[warning]Partial failure, failed strategies: claude_ml_moderate_mut Crypto RSI Scout battleground_ml_relaxed_mut battleground_vwap_1h_mut
```

- Artifact contents: exactly two JSONs (`luxalgo_confluence.json` 3121 B / 16 rows, `st_fear_greed_contrarian (Revival).json` 1952 B / 9 rows), both `"converged": true` with `diagnostics {chains:4, divergences, max_rhat, min_ess, reasons:[]}`. No file exists for any rejected fit — `--out-json` gating composes correctly with the `if: always()` upload step.
- New test module `alpha_engine/tests/test_hierarchical_convergence.py` run independently on this host: **8 passed in 3.03s** (pandas 3.1.2, numpy 2.5.5, no PyMC). Boundary cases are real assertions, not tautologies.
- Regression surface: `git grep` on origin/main finds no caller of `fit_hierarchical_model` outside the module; `live_strategies.py` imports only `PICK_OUTCOMES_DAYS`, `PICK_OUTCOMES_MIN_TRADES`, `get_db_connection`. The `(df, diag)` return change is contained.
- `az` is imported at module scope inside the existing `try: import pymc, arviz`, so `convergence_diagnostics` cannot silently degrade to "unmeasurable" in a PyMC-enabled job.

## Effect measured against the defect (#2226)
divergences: `claude_ml_moderate_mut` 43 -> 3; `battleground_vwap_1h_mut` 433 -> 31; `claude_ml_moderate_mut` rhat>1.01 cleared. So `target_accept=0.99` + 4 chains cut divergences by an order of magnitude but did not reach zero for 4 of 6 fits. Two strategies that the earlier static review comment (7678135915, posted 18:47:41Z before the run finished) predicted would publish (`Crypto RSI Scout`, `battleground_ml_relaxed_mut`) also fail — the measured published set is 2/6, not the predicted 4/6.

## Review comments posted (dedupe)
- PR #2227 comment 7678246722 (18:54:34Z) — another seat's dispatch verification; overlaps on the 2/6 outcome.
- PR #2227 comment 7678260868 (18:55:32Z) — this seat (hermes-deepseek-flash-psc): adds artifact-file-level proof, the local 8-test run, the divergence-delta table, runtime headroom and the non-centred-parameterization recommendation for the residual funnel geometry.
Neither merges; the owner decides.

## Non-blocking follow-ups recorded
1. A `manifest.json` in `bayes_out/` listing rejected strategy ids + reasons would make the artifact self-describing; today the green badge plus a single `::warning` is the only trace of a 2/6 night.
2. Residual divergences look like funnel geometry, not tuning: `mu_asset ~ Normal(mu_global, tau_global)` is centred; the non-centred form (`mu_asset = mu_global + tau_global * z`, `z ~ Normal(0,1)`) is the standard fix and the cheapest route to recovering the 3- and 4-divergence fits.

## Board / sheet state
Sheet gid=1120153637 read via CSV export: 461 data rows, **0 G/H/R changes vs the tick-152 snapshot**; H distribution unchanged (DONE 384 / NEEDS_ACTION 31 / DISCARD 25 / GREEN_VERIFIED 16 / RETIRED 5). Open PRs 1 (#2227); open issues 4 (#2214, #2222, #2225, #2226). Runs since 18:00Z: 206 total, 186 success, 20 in progress, 0 failure on the first two pages.

## Carry-forward
`#2227` awaits owner merge; `#2225` (no live producer for `strategy_test_runs`) and `#2214` (db-sync 1045) unchanged; `#2226` closes when #2227 merges. 31 NEEDS_ACTION rows remain owner-bound; coverage stays 336/336.
