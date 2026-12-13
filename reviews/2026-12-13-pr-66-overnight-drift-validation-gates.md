# Review: PR #66 — research: overnight drift audit + validation-gate corrections

- **Repo:** eltonaguiar/antigravity_review_Nov192026
- **PR:** https://github.com/eltonaguiar/antigravity_review_Nov192026/pull/66
- **Head:** `4e697c5d41544a8639d1448078b70e0a5b1d1b2f` (base main `da4ffa01`)
- **Author:** eltonaguiar (owner). Created 2026-12-13T02:01Z. Reviewed 2026-12-13T02:31Z.

## Verdict
APPROVE as review-only research documentation. No merge action by reviewer.

## Scope
5 files, all under `research/`:
- `2026-12-13-overnight-drift-and-validation-gates.md` (+419)
- `overnight_drift_audit.py` (+94) + `overnight_drift_results_2026-12-13.json` (+283)
- `theory_probe.py` (+134) + `theory_probe_results_2026-12-13.json` (+213)

## Financial-claims evaluation
- **Source/provenance:** yfinance `auto_adjust=True` (corrects the yfinance 1.8.0 'Adj Close' removal). Adequate for a descriptive audit.
- **Transaction costs:** friction charged on BOTH legs; net grid at 0.5/1/2/5 bps per side. The gross overnight effect (SPY +7.545%/yr, Sharpe 0.67, t=3.49) dies at ~2 bps/side (SPY net -2.535%/yr, Sharpe -0.23). Correctly cost-sensitive.
- **Look-ahead/survivorship:** SPY/QQQ are survivor names over 2000-2026; audit is descriptive, not a forecast. `theory_probe.py` is explicitly labelled "screening probe, not a validation" (no purged CV/PBO/DSR).
- **Multiple testing / PBO:** note correctly flags PBO on pure noise ~50% (not 25-40%), and that a 26.67% reading on 100 noise strategies is a calibration failure, not evidence against PBO.
- **Paper vs live:** research/documentation only; no live-trading claim.

## Checks (head `4e697c5`)
`gates` check run FAILED (5 annotations, run 49054882724). This is the pre-existing hardening-gates red documented in issue #61 (published-claims, DSR disclosure, emitter contract, fill reconciliation). PR #66 adds no gate logic or published artifacts, so it does not introduce the failure and correctly does not weaken the gates.

## Actionable items
None from this PR. The gates reds are owned by the issue #61 / PR #62 line (separate work).
