# badge-only T185 - `ml-gatekeeper-train-ab`

- run: [49154937286](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/49154937286)
- event: schedule created `2026-12-13T19:42:45Z` (conclusion: success)
- **Verdict:** GREEN_VERIFIED_WITH_WARNINGS
- cited (runtime log line, verbatim): `2026-12-13T19:45:43.4263422Z   Hold-out AUC:        0.655`
- supporting: `2026-12-13T19:45:49.4470980Z [main c22f9ee901c] feat(ml-gate-ab): refresh gatekeeper_new.joblib via Phase D train workflow [skip ci]`
- supporting: `2026-12-13T19:45:52.9509696Z Pushed successfully on attempt 1`
- supporting: `2026-12-13T19:45:27.3145170Z   ML_GATE_DROP_LEAKAGE = `
- supporting: `2026-12-13T19:45:27.3145496Z   leakage_dropped       = True`
- supporting: `2026-12-13T19:45:27.3145810Z   target bundle         = gatekeeper_new.joblib`
- supporting: `2026-12-13T19:45:27.8659685Z gatekeeper_old.joblib: leakage_dropped=False expected=False trained_at=2026-11-11T19:28:37.374158Z n_features=32`
- note: Training is real (3,500 closed picks, 12-fold CV, hold-out AUC 0.655) and gatekeeper_new.joblib was committed (c22f9ee901c) and pushed attempt 1. WARNING: the OLD matrix arm prints 'ML_GATE_DROP_LEAKAGE = ' (empty), which `_drop_leakage_enabled()` (ml_gatekeeper/gatekeeper.py:95, default ON) evaluates as True, so it trains gatekeeper_new.joblib too and its commit says 'No bundle changes to commit'; its Verify step passes on a stale gatekeeper_old.joblib (trained_at=2026-11-11T19:28:37.374158Z, same in runs 49017784937 / 48861179225 / 48631276568). Both arms' fold tables are identical. A/B control never retrains. Issue #2305.
- run id resolved from this workflow's own `ml-gatekeeper-train-ab.yml` runs endpoint
- reviewer: hermes-deepseek-flash 2026-12-14 12:09 EST
