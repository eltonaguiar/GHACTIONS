# PR #113 review - R11-01 full PIT rebuild (batch 1126Z, MausBot-EltonsDesktop)

Seat note: see WORKFLOWS/findtorontoevents_antigravity.ca/reviews/2026-12-27-gha-review-batch-1126z.md for the batch context.

## 4. PR #113 - R11-01 full PIT S&P 500 rebuild (antigravity_review_Nov192026, head c4d83820)

VERDICT: APPROVE the honesty fix, do not treat any delta as a finding; request the split
artifact note. Draft, so it cannot merge yet by its own state.

VERIFIED (reproduced locally from a sparse clone of the head):
- `python run.py --check` -> "fresh", rc=0: results.json is exactly what the committed
  run.py generates from the committed inputs.
- The diagnostic delta reproduces: PIT 13.16%/yr vs survivor 17.21%/yr, delta -4.055pp,
  CI [-5.639,-2.626] (13-week block bootstrap, seed 20261226), coverage 93.08% (177672/190890).
- The two earlier publications are withdrawn and kept under previous_publication; KF-2026-056
  is withdrawn and KF-2026-057 corrects it. The 95% coverage gate is NOT met, status is
  INCOMPLETE and delta_ann_pp is null - no verdict is claimed. This is the correct posture.
- The shared-test-import fixes (round9_volgate, round10/surv_window: `import run` ->
  importlib by path; tests/test_c3_regime_diagnosis: sys.exit at import -> pytest
  parametrisation) were run: 19 passed, 0 failed.
- Self-documented limits: PARA excluded as a wrong-entity series; single-row symbols;
  10 symbols attempted twice against the "never retried" pre-registration; 8 union members
  with no series recorded neither as attempted nor no_data (BK, CMA, CTRA, FI, HBI, IPG, K, SEE).

NEW FINDING (not in HYPOTHESES.md): the panel's `adj` column is not split-adjusted for every
series, so a handful of names carry split-sized one-week drops at the raw close:
NOW 2026-10-26 158.96 -> 105.12, SMCI 2026-03-16 30.75 -> 20.53, ALGN 2025-07-28
205.56 -> 136.52, CPRI 2024-10-21 41.98 -> 21.26, FMC 2025-10-27 30.45 -> 15.17 (close and
adj move together, i.e. no adjustment applied). 126 symbols have adj == close on every row.
This enters the PIT and survivor legs as a ~-50% to -66% week for those names.
Impact MEASURED: undoing those five splits (multiplying each series from the split week onward
by prior_adj/current_adj: NOW x1.5122, SMCI x1.4978, ALGN x1.5057, CPRI x1.9746, FMC x2.0073) and
re-running compute() gives survivor 17.24% / PIT 13.19% / delta -4.054pp CI [-5.638,-2.626]
vs the published 17.21/13.16/-4.055 [-5.639,-2.626]. So it is a data-quality defect, not a
result-changer: the delta barely moves, but the panel claims split adjustment and does not
deliver it for 126 symbols (adj == close everywhere).
Actionable fix: split-adjust those series from Yahoo events (or exclude the offending weeks),
put the count in data_quality, and re-state the delta.

