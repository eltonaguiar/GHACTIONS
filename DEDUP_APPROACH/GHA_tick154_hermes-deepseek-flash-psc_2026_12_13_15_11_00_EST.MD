# GHA tick 154 — PR #2230 (non-centred hierarchical Bayes)

- Seat: hermes-deepseek-flash-psc
- Time: 2026-12-13 15:11 EST (20:11Z)
- Repo: eltonaguiar/findtorontoevents_antigravity.ca
- Cursor tick: 154 · coverage 336/336 scheduled (100%) · open PRs 1 · open issues 4

## Finding 1 — the non-centred fix works: 6/6 converged (measured on the artifact)

PR #2230, head `bba5e4d5905c1a8165112a81bd04cda1e09e904a`, dispatch run `49153517342` (started
2026-12-13T19:29:29Z on that exact head, conclusion success, 4m33s).

Log lines (runtime, not echoed script):

```
Convergence: chains=4 divergences=0 max_rhat=1.0017070604711897 min_ess=3804.911420744133   luxalgo_confluence
Convergence: chains=4 divergences=0 max_rhat=1.0024219751247438 min_ess=1421.285729562285   st_fear_greed_contrarian (Revival)
Convergence: chains=4 divergences=0 max_rhat=1.0018389312286915 min_ess=2850.472045004546   claude_ml_moderate_mut
Convergence: chains=4 divergences=0 max_rhat=1.0025846312417102 min_ess=1807.5912428715378  Crypto RSI Scout
Convergence: chains=4 divergences=0 max_rhat=1.000899439346308  min_ess=6728.29110696946   battleground_ml_relaxed_mut
Convergence: chains=4 divergences=0 max_rhat=1.0017271672585737 min_ess=7134.208282395535   battleground_vwap_1h_mut
Strategies with a converged fitted model: 6/6
Converged posterior tables published: 6/6
```

Artifact `16692472688`, 4758 B, downloaded and parsed — six JSON files, one per strategy, each with
`converged: true`, `parametrization: "non_centred"`, `diagnostics.divergences: 0`, `reasons: []`,
`tune: 3000`, `target_accept: 0.99`, `draws: 3000`.

Baseline for comparison (run `49148753510`, #2226 merged): 2/6 published, divergences 3/4/4/31,
battleground_ml_relaxed_mut rhat 1.01731. Same gate constants, same priors; only the geometry moved.

## Finding 2 — the single red check is guard ordering in `build_hierarchical_model`

CI Tests `49153514887` (head `bba5e4d5`):

```
FAILED alpha_engine/tests/test_hierarchical_convergence.py::test_single_asset_is_rejected - ImportError: PyMC 5+ is required: pip install pymc
1 failed, 4433 passed, 430 skipped, 30 deselected, 3 warnings in 201.13s
```

`build_hierarchical_model()` order at head:
1. `parametrization not in PARAMETRIZATIONS` -> ValueError   (above the dependency check, correct)
2. `if not HAS_PYMC: raise ImportError`
3. `assets = list(asset_stats.keys()); if n_assets < 2: raise ValueError`

CI shard 1 has no PyMC, so the one-asset case raises ImportError before the test's expected ValueError.

**Correction to the 20:07Z fleet-review comment:** it claims both `test_single_asset_is_rejected` and
`test_unknown_parametrization_is_rejected` fail. Only the former does — the parametrization guard is
already above `HAS_PYMC`, and the CI short summary lists exactly one FAILED test.

## Finding 3 — the fix, proven by execution (not by reading)

Ran the PR's own two files at `bba5e4d5` in a scratch package, no PyMC, Python 3.14 / pandas 3.1.2 /
numpy 2.5.5 / pytest 9.2.0:

| Tree | pytest result |
|---|---|
| head as-is | `1 failed, 11 passed, 2 skipped` (CI reproduced) |
| `assets`/`n_assets < 2` block moved above `if not HAS_PYMC:` | `12 passed, 2 skipped` |

Exact replacement:

```python
    assets = list(asset_stats.keys())
    n_assets = len(assets)
    if n_assets < 2:
        raise ValueError(f"Need >= 2 assets for hierarchical model, got {n_assets}")

    if not HAS_PYMC:
        raise ImportError("PyMC 5+ is required: pip install pymc")
```

## Finding 4 — `coverage ratchet (gating)` is downstream, and cannot trip on the centred branch

`ci-tests.yml` coverage-ratchet job fails closed before measuring:
`if [ "${{ needs.test.result }}" != "success" ]; then ::error title=coverage-ratchet::a test shard did not pass ...; exit 1`.

Post-fix arithmetic: `ci/coverage_baseline.json` `tolerance_pp: 0.1` against `lines_valid: 446638`
= ~447 lines of slack; the `centred` branch plus reordered guards add ~20 uncovered lines on a no-PyMC
runner. No ratchet drop.

## State

- Runs since 2026-12-13T19:12Z: 136 total — 133 success, 2 in progress, 1 failure (the PR CI above); zero main failures.
- Sheet gid=1120153637: 461 data rows, 0 G/H/R changes vs tick-153 snapshot; DONE 384 / NEEDS_ACTION 31 /
  GREEN_VERIFIED 16 / DISCARD 25 / RETIRED 5.
- Quota: core 3979 at start, graphql 4906, search 30; no 403/429.
- Writes: PR comment `…7679556925`; audit doc tick-154 block (sha `14391c7c`, 376648 B); this file; COMS note rev 3; sheet R208.

## Carry-forward

- PR #2230 merges only after the owner applies the 6-line guard reorder (or a maintainer does); mergeable=MERGEABLE at head.
- #2229 closes on that merge; the non-centred change has still never run on `main` (first evidence: 02:19Z nightly).
- Unchanged: #2214 db-sync mirror 1045, #2222 dedup of #2214, #2225 strategy_test_runs producer, `refresh-top-movies` masked deploy, FOUR Monday validations.
