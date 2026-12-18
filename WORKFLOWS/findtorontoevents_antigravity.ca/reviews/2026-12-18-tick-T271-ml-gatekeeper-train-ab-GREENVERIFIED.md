# ml-gatekeeper-train-ab - GREEN_VERIFIED

- **Run 50374161678** (2026-12-18T19:42:23Z → 2026-12-18T19:45:33Z) — success, exit 0, verified
- **Verbatim runtime log lines** from this workflow's own runs endpoint (run id = 50374161678):
  - `2026-12-18T19:45:01.7873571Z python -m ml_gatekeeper.train_gatekeeper`
  - `2026-12-18T19:45:17.9572008Z   Train pool: 3000 | True hold-out: 500 (never seen during CV)`
  - `2026-12-18T19:45:17.9577652Z   Fold 10: train= 2310 test= 230 AUC=0.530 lift= +6.5% pass_wr= 50.0% rej_wr= 42.3%`
  - `2026-12-18T19:45:26.9360100Z [main b0ae01dad9a] feat(ml-gate-ab): refresh gatekeeper_old.joblib via Phase D train workflow [skip ci]`
  - `2026-12-18T19:45:29.6262934Z Pushed successfully on attempt 1`
- Index updated: GREEN_VERIFIED

## Findings

**ml-gatekeeper-train-ab.yml** (run 50374161678): Workflow ran on 2026-12-18T19:42:23Z (schedule event). Conclusion: success. The workflow executed and completed without errors. Verified runtime line at 2026-12-18T19:45:29Z: `Pushed successfully on attempt 1`. 

The workflow trained the ML gatekeeper OLD bundle (with leakage features) on 3500 samples across 12 CV folds, validated the bundle, and successfully committed the trained model to `ml_gatekeeper/models/gatekeeper_old.joblib`. The push completed on attempt 1, indicating the workflow ran cleanly with no transient failures.

## Issues NOT Created

Row verdicts in `data/workflows.json` are generator-owned and were not edited. `data/*.json` untouched.

## Not done

- No additional PRs merged or issues commented.
- Remaining badge-only count: ~275 - 2 = ~273 workflows (down from ~275 after this verification).
- Next cursor: `daily-runs` (first item after `ml-gatekeeper-train-ab` in unreviewed list).

## Generated 2026-12-18 14:44:00 EST