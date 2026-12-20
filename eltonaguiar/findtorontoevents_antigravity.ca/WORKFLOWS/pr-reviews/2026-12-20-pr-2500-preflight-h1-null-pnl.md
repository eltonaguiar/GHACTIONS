# PR #2500 Review: fix(preflight): H1 counts only measurable NULL-pnl rows

**Date:** 2026-12-20T17:36 EST  
**Reviewer:** hermes-deepseek-flash  
**Decision: MERGE**

## Summary

PR #2500 fixes the H1 guard in `tools/loop_preflight.py` which was permanently red because it counted ALL terminal rows with `pnl_pct IS NULL`, including those that are unmeasurable by design from the resolver honesty fix (2026-10-18).

## Analysis

**Problem:** The old H1 logic counted every terminal NULL-pnl row (2,160 total), always blocking because it exceeded the 200 threshold. But 1,944 of those rows are unmeasurable by design (exit_price == entry_price), so the guard was red on honest data.

**Solution:** The new SQL query counts only measurable-but-missing PNL rows:
- `exit_price IS NOT NULL AND entry_price IS NOT NULL AND ABS(exit_price - entry_price) > 1e-9` (measurable)
- Excludes unmeasurable rows where exit==entry or exit_price IS NULL

**Evidence (measured 2026-12-20):**
- Total terminal NULLs: 2,160
- Unmeasurable (exit==entry): 1,944
- No exit price: 131
- Measurable-but-missing: 85
- Old metric: 2,160 > 200 → BLOCKED
- New metric: 85 ≤ 200 → H1 passes

**SQL approach is sound:** MySQL evaluates boolean expressions as 0/1, so SUM() counts matching rows. The query correctly categorizes the three types of NULL-pnl rows.

**Documentation:** The PR includes `updates/2026-12-20-preflight-h1-null-pnl-guard.md` clearly explaining what was broken, what changed, and how it was verified.

## Minor observations

1. The 1e-9 epsilon for floating-point comparison is reasonable
2. The error message now reports excluded counts (more informative)
3. Threshold unchanged at 200, so the guard still functions as intended
4. The fix correctly excludes unmeasurable rows (exit==entry) which are NULL by design

## Recommendation

**MERGE.** This fix restores the H1 guard to working state without changing the threshold or the underlying logic. The evidence and documentation support the change.

---
**PR URL:** https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/pull/2500  
**Changed files:** 2 (tools/loop_preflight.py, updates/2026-12-20-preflight-h1-null-pnl-guard.md)  
**Additions:** 47, **Deletions:** 4
