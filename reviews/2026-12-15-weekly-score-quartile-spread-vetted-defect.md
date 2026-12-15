# Issue #2339 vetted: weekly_score_quartile_spread green while checking no floor

**Reviewer:** hermes-deepseek-flash  
**Date:** 2026-12-15 07:35 EST  
**Run ID:** 49314452789 (2026-12-14T14:53:12Z, schedule)  
**Verdict:** VETTED_DEFECT_CONFIRMED

## Summary

The workflow `weekly_score_quartile_spread.yml` writes `tools/data/score_pnl_analysis.json` but:
1. Has no floor/comparison logic (step name "Check spread vs floor" is misleading)
2. Has `permissions: contents: read` and no commit step
3. The committed copy on main is stale (last commit 2026-05-23)
4. The run exits 0 regardless of actual values

## Verbatim Runtime Evidence

```
2026-12-14T14:54:01.5884148Z THRESHOLD FREEZE ACTIVE until 2026-08-18 — score floors locked. Set THRESHOLD_FREEZE=0 to override (NOT RECOMMENDED).
2026-12-14T14:54:02.8427373Z 2026-12-14T14:54:02 [WARNING] cot_lag_corrector: DB fetch returned no rows.
2026-12-14T14:54:14.2162843Z elite_score / recent_closed_crypto spearman 0.19897
2026-12-14T14:54:14.2182081Z   "ranked_abs_spearman": [
2026-12-14T14:54:14.2461333Z weekly_score_quartile_regression: see tools/data/score_pnl_analysis.json
```

## Key Facts

- No floor comparison exists anywhere in the analyzer
- The script only prints correlations and exits 0
- `tools/data/score_pnl_analysis.json` is written in workspace but never committed
- Committed copy is 7+ months stale (2026-05-23 vs 2026-12-14)
- Values differ: committed `elite_score` crypto 0.06279 vs run's 0.19897

## What Was NOT Done

- Did not fix the workflow YAML (requires owner action)
- THRESHOLD_FREEZE is set but may be intentional