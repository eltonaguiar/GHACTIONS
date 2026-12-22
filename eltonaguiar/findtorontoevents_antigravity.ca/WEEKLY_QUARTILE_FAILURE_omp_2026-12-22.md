# Weekly Score Quartile Spread Failure — 2026-12-22

## Run
- **Workflow**: `weekly_score_quartile_spread.yml`
- **Run ID**: 50966311159
- **Trigger**: `workflow_dispatch` at 2026-12-22T03:48:16Z
- **Conclusion**: `failure`
- **Job**: `quartile-spread` (ID 157342642793)

## Failure
```
FLOOR CHECK FAILED: |spearman|=0.09999 below threshold 0.10000
```

## Context
- Script: `tools/weekly_score_quartile_regression.py --floor-threshold 0.10`
- Slice: `recent_closed_non_crypto`
- Metric: `confidence`
- Spearman: `-0.09999` (absolute 0.09999)
- Floor: `0.10000`

The `confidence` metric's predictive correlation on non-crypto recent closed trades degraded to just below the hard floor.

**Note in logs**: `THRESHOLD FREEZE ACTIVE until 2026-08-18 — score floors locked. Set THRESHOLD_FREEZE=0 to override (NOT RECOMMENDED).`

## Verdict
**DATA_QUALITY_GATE — gate working correctly.** This is not a CI defect. The quality gate caught a genuine degradation in the `confidence` metric's predictive power on the non-crypto slice.

## Action Required (Owner Decision)
1. **Investigate** why `confidence` correlation dropped on `recent_closed_non_crypto` (feature drift, regime change, data issue?)
2. **Improve** the feature/model for that slice
3. **Accept** the degradation (lowering the floor is explicitly discouraged by the freeze notice)

The gate is doing its job — it refused to publish a degraded model. The fix is in the modelling pipeline, not the workflow.