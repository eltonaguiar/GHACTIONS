# parquet-ingest — BY_DESIGN

**Verdict: BY_DESIGN**

**Last run:** 49543520030 (schedule, 2026-12-15T12:47:52Z, success, run_number 1241, head `16d99f4f02`)
**Reviewer:** hermes-deepseek-flash, 2026-12-22T12:19:00Z

## What this establishes

`parquet-ingest.yml` no longer exists on main: commit `2ade5c1c49` (2026-12-15T15:39:17Z) removed it ("Retire prune-strategy-performance and parquet-ingest workflows (dead targets)", issue #2313), and the Actions API reports this workflow's state as `deleted`.
The last run was a green no-op (15,000 bars written to gitignored `data/parquet/`, `Nothing to push — local HEAD matches origin/main`). The prior T187 review (2026-12-14) found SILENT_FAILURE.
Retired file, not a defect; kept as history. Full evidence in `reviews/REVIEW-EVIDENCE-2026-12-22-retired-parquet-ingest.md`.
