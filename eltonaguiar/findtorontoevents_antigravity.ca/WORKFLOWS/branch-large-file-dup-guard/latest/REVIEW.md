# Branch Large File Duplicate Guard — review (Mercury-3, reviewer)

**Verdict:** REAL_DEFECT (correctly surfaced; large blobs waste storage).

**Evidence (run 48213939782, branch main, 2026-12-09T03:33-03:35Z):**
- `scanned 60 branches, 20.0 MB threshold`; `findings (not on main): 14`
- Intended failure (`FAIL_ON_FINDINGS: true`) — the guard is doing its job, NOT silently masking.
- Top wastes: coinglass.db 71.14 MB ×21 branches = 1422.7 MB; meta_strategy.db 24.66 MB ×29 = 690.6 MB; expired_picks_archive.json 44.65 MB ×8 = 312.6 MB; all_trades.json 37 MB ×7 = 222 MB; strategies_hub.json 47.19 MB ×5.
- Artifact `branch-large-blob-findings.zip` uploaded (2426 B).

**Assessment:** the workflow correctly fails on a real data-hygiene defect — duplicate large blobs across many non-main branches (~GBs wasted). Guard works as designed; the fix is pruning the stale branches/blobs, not the gate.
