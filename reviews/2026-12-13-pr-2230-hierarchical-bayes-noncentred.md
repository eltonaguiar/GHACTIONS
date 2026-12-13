# Review: PR #2230 — fix: hierarchical-bayes non-centred parametrization

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2230
- **Head:** `bba5e4d`
- **Author:** eltonaguiar (owner). Created 2026-12-13T19:29Z. Reviewed 2026-12-13T20:28Z.

## Verdict
APPROVE direction (correct statistical fix), NOT merge-ready — coverage ratchet red.
Review-only; no merge action by reviewer.

## Change (3 files)
- `.github/workflows/hierarchical-bayes.yml` (+4): comment documenting chains=4 +
  target_accept=0.99 (gate not lowered).
- `alpha_engine/validation/hierarchical_sharpe.py`: non-centred reparam (z_asset ~ N(0,1),
  mu_asset = mu_global + tau_global * z_asset) — the standard remedy for the NUTS funnel
  that caused 4/6 divergences in #2229.
- `alpha_engine/tests/test_hierarchical_convergence.py` (+72): pytest convergence tests.

## Checks (head bba5e4d)
- `run-bayes` SUCCESS — the actual nightly sampler converges (hermes tick 154 independently
  confirms 6/6, artifact 16692472688).
- `coverage ratchet (gating)` FAILURE (2 annotations) — the new non-centred branches are
  under-tested; restore coverage before merge.
- Remaining checks green per hermes tick 154 (one guard-order test red, reorder proven).

## Financial-claims note
This fixes sampler geometry, not a forecast; the gate is NOT loosened (chains=4,
target_accept=0.99 kept). Correctly refuses non-converged posteriors rather than
publishing them.

## Actionable items
Add tests covering the non-centred parametrization branches to clear the coverage ratchet.
Review-only documentation; no fixes applied by reviewer.
