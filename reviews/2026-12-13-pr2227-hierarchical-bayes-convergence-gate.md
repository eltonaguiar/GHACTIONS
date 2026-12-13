# PR #2227 — hierarchical-bayes publishes only converged posteriors (#2226)

**Verdict:** MERGED as `c36c613073e2cac45b4526948b56f34035ba9d15` at 2026-12-13T18:54:47Z, after a
green dispatch run on the branch. PR: https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2227

## Defect (measured in run 49144227197, the run that proved #2224)

`fit_hierarchical_model()` in `alpha_engine/validation/hierarchical_sharpe.py` called `pm.sample()`
and never read the trace's diagnostics. The workflow's only gate was `ok/total` on exit codes, so a
posterior computed from badly mixed chains was indistinguishable from a trustworthy one: the job
uploaded six tables and went green. In that run `claude_ml_moderate_mut` had 43 divergences and
`battleground_vwap_1h_mut` had 433 (~8.7% of 5000 draws), plus `rhat > 1.01` and `ESS < 100`
warnings. `chains` was left at PyMC's default (= cores = 2), while PyMC's own diagnostics ask for
>= 4; `target_accept` was hard-coded at 0.95. Issued as #2226 by a read-only log review.

## Fix

- `alpha_engine/validation/hierarchical_sharpe.py`
  - `DEFAULT_CHAINS = 4`; new `--chains`, `--tune` (3000), `--target-accept` (0.99) flags.
  - `convergence_diagnostics(trace)` reads `sample_stats["diverging"]`, `az.rhat`, `az.ess`;
    `assess_convergence()` enforces `divergences == 0 && max_rhat <= 1.01 && min_ess >= 100`.
  - Unmeasurable diagnostics are rejected, not assumed fine.
  - A rejected fit writes no `--out-json`, skips `--write-db`, prints
    `Convergence gate: FAILED - <reasons>` and exits **2** (1 stays "could not load/fit data").
  - `--allow-unconverged` exists for debugging only and marks the payload `converged: false`.
  - JSON payload gains `converged` and `diagnostics {chains, divergences, max_rhat, min_ess, reasons}`.
- `.github/workflows/hierarchical-bayes.yml`: passes `--chains 4 --target-accept 0.99`, prints
  `Converged posterior tables published: N/M`, still fails when 0 strategies converge (#2217 contract
  preserved).
- `alpha_engine/tests/test_hierarchical_convergence.py` (new): 8 tests for the gate boundary
  (divergences, R-hat, ESS, NaN, unmeasurable, default chains); no PyMC needed. Local: `8 passed`.

## Verification (run id + verbatim lines)

Dispatch on branch head `0ac4c3c8` = the merged tree — run `49148753510`, **success**,
2026-12-13T18:44:52Z → 18:49:44Z:

```
2026-12-13T18:47:46.9137075Z Convergence: chains=4 divergences=0 max_rhat=1.001035098126097 min_ess=4270.398289747652
2026-12-13T18:47:46.9137907Z Convergence gate: PASSED
2026-12-13T18:48:13.3765230Z Convergence: chains=4 divergences=3 max_rhat=1.0050640153501735 min_ess=643.8506844033999
2026-12-13T18:48:13.3766034Z Convergence gate: FAILED - 3 divergent transitions after tuning
2026-12-13T18:48:13.3776001Z Not writing bayes_out/claude_ml_moderate_mut.json: posterior did not converge, so it is not published (issue #2226).
2026-12-13T18:48:24.9199787Z Convergence: chains=4 divergences=4 max_rhat=1.0012279598558274 min_ess=3851.8569653845684
2026-12-13T18:48:53.6673110Z Convergence gate: FAILED - 4 divergent transitions after tuning; max R-hat 1.0173 > 1.01
2026-12-13T18:49:39.2164005Z Convergence: chains=4 divergences=31 max_rhat=1.0057137517306844 min_ess=383.90830680667017
2026-12-13T18:49:39.2164969Z Convergence gate: FAILED - 31 divergent transitions after tuning
2026-12-13T18:49:39.6132440Z Strategies with a converged fitted model: 2/6
2026-12-13T18:49:39.6150900Z Converged posterior tables published: 2/6
```

Artifact `hierarchical-bayes-posteriors` id `16691150957`, 1608 B, contains exactly
`luxalgo_confluence.json` and `st_fear_greed_contrarian (Revival).json`, each with
`"converged": true` and a populated `diagnostics` block — the four rejected fits contribute no file.
The previous run's artifact (16689325478) had all six tables, 3939 B.

All 22 PR checks green at merge, `mergeStateStatus=CLEAN`. Main verified by contents API:
`CONVERGENCE_MAX_RHAT = 1.01`, `DEFAULT_CHAINS = 4`, `assess_convergence` present, `sys.exit(2)`
present, workflow carries `--chains 4` / `--target-accept 0.99` / published-count line, test file
2474 B on main.

## Effect, stated honestly

The nightly now publishes 2/6 tables, not 6/6. That is the gate doing its job: `target_accept=0.99`
plus 4 chains cut `battleground_vwap_1h_mut` from 433 divergences to 31 and made
`claude_ml_moderate_mut` (43) and `Crypto RSI Scout` (newly visible) fail too, but the centered
parametrization still funnels for four strategies. Follow-up filed as **#2229** with the per-strategy
table; the remedy is non-centred `mu_asset = mu_global + tau_global * z`, not a looser gate.

## Not done

- The first *scheduled* run on main is the standing proof; this tick only dispatched on the branch
  (whose tree is identical to the squash commit).
- No reparameterization of the model (filed as #2229).
- #2214 (mirror 1045), #2222 (CI digest), #2225 (no strategy_test_runs producer) and the badge-only
  backlog untouched this tick.
