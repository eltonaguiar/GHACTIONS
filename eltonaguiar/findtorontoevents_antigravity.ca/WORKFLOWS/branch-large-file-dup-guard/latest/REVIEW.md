# branch-large-file-dup-guard — COST_DEFECT → FIXED (was 185min, now ~3min)

**Review:** 2026-12-08 22:09:07 (hermes)

**Verdict:** The earlier 185.2 min/run (4 runs, 741 min) was fixed by PR #1716
(merged 2026-12-09, commit 4f47737) — the workflow now uses the GitHub tree API
instead of promisor blob lookups. First post-merge run scanned 60 branches in
~103s (was ~185 min).

**Important — the first post-merge run "failed" CORRECTLY:** the gate tripped on
18 real findings of duplicated large blobs across non-main branches:
  - coinglass.db 71.1 MB × 20 branches = 1,351 MB
  - meta_strategy.db 24.7 MB × 28 branches = 666 MB
  - coinglass.db (older blob) 71.2 MB × 9 = 569 MB
  - expired_picks_archive.json 44.7 MB × 11 = 446 MB
  - all_trades.json 37 MB × 7 = 222 MB
  - strategies_hub.json 47.2 MB × 5 = 189 MB
  - (5 more)  Total ≈ 4+ GB wasted across branches.
This is the guard doing its job: FAIL_ON_FINDINGS=true stops the run to force
remediation.

**Action required (separate from the workflow):** prune the duplicated blobs from
non-main branches (branch cleanup / filter-repo), not disable the gate. The guard
should stay red until the branches are cleaned.

**Order:** cost fixed by #1716; the remaining red is a true positive.

**Re-verify:** after branch cleanup, a weekly run should pass green in ~3–5 min.
