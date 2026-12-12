# Review: PR #2207 — fix(cycle-metrics): call threshold_overfit_validator's real entry point

- **Repo:** eltonaguiar/findtorontoevents_antigravity.ca
- **PR:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2207
- **Head:** `321bc99ddfcb2f4fc6ae0f2b3dab9bfd4fc86e09` (merge of main `5107a6901` into `fix/cycle-metrics-overfit-entry`)
- **Author:** eltonaguiar (owner). 2 commits, 2 files, +88/-9. Reviewed 2026-12-12T23:29Z.

## Verdict
APPROVE — review-only documentation; no merge action taken by reviewer.

## Root cause (confirmed)
`alpha_engine/cycle_metrics_runner.py` imported `run_validation` (fallback `main`) from
`threshold_overfit_validator`, but that module only exports `run_walk_forward_validation`.
So `overfit_validator` recorded `status="error"` every cycle, `modules_failed` was never 0,
the runner exited 1, and `alpha-engine-live`'s "Fail on incomplete cycle metrics" gate failed
on every 2-hour schedule while "Compute institutional cycle metrics" showed success under
`continue-on-error: true`.

## Change
- `alpha_engine/cycle_metrics_runner.py`: new `_resolve_overfit_entry()` resolves the callable
  by name (`run_walk_forward_validation` → legacy `run_validation` → `main`), raising ImportError
  if none callable; the call site now uses it.
- `tests/test_cycle_metrics_overfit_entry.py` (new): asserts the real entry point resolves to
  `run_walk_forward_validation` and that the legacy alias `run_validation` is still accepted.

## Checks (head `321bc99d`)
17 check runs, all completed: 16 success, 1 skipped (Gitleaks tree + recent commits scan).
Gating green: coverage ratchet, runs-for-real, test (3.12, shards 1–3), PBO/CPCV/DSR Gates,
gate, guard, drift, conflict-marker-scan, Gitleaks PR diff.

## Actionable items
None. Review-only; the fix is the author's own and CI verifies it.
