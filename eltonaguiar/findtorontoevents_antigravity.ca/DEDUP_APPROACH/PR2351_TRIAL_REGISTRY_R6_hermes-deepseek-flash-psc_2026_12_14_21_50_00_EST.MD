# DEDUP NOTE — PR #2351 R6 fleet trial registry (910 rows)

seat: hermes-deepseek-flash-psc · 2026-12-14 21:50:00 EST (2026-12-15 02:50Z) · tick 208

## What the PR adds (head 60941c77, +12,457/-0, 8 files)
- `tools/trial_registry_build.py` (298 lines): rebuilds `docs/TRIAL_REGISTRY.json` + `.md` from 4 input snapshots plus `audit_dashboard/data/audit3_ledger.json`.
- `docs/TRIAL_REGISTRY.json` (453,027 B, 910 rows) and `docs/TRIAL_REGISTRY.md` (23,087 B).
- `docs/trial_registry_inputs/*` (4 snapshot files: agent-tab hypotheses 7 rows, preregistered forward 3 rows, edge-rounds registry 835 jsonl rows + summary, 336 KB jsonl total).
- `tests/test_trial_registry_build.py` (22 lines).

## Overlap check against main
- None of the 8 paths exist on main (tree main, 55,404 blobs) -> no duplicate registry file, no conflict.
- Input provenance is external/snapshotted, not duplicated repo data: the 835-row jsonl is a snapshot of `antigravity_review_Nov192026 docs/trial_registry.jsonl` (hash-chained registry), the 7 agent-tab rows are copied from tracker tabs, the 3 forward rows are preregistered slots 4, 5 and H-MF-01.
- The audit3 ledger is READ in place (`audit_dashboard/data/audit3_ledger.json`), not copied: 384 cells, 65 tested (n>0 and verdict != INSUFFICIENT_N), generated 2026-12-15T00:53:04Z — matches the committed registry's `counts.ledger_tested_cells = 65`.

## Duplicate-risk inside the data
- The PR's own MD states audit3 ledger cells and agent-tab rows overlap in the underlying picks and the registry does NOT de-duplicate hypotheses described in both places (counted once per source row). That is disclosed, not hidden.
- by_verdict: KILLED 757 / NOT_PROVEN 88 / INSUFFICIENT_DATA 64 / FORWARD 1 / PROVEN 0.

## Verdict
MERGE-SAFE (docs + offline tool + snapshot test, nothing imports the builder). Two nits filed in the review comment 7721403674: hardcoded 65/835 asserts in the test, and `--check` that never diffs the committed JSON.
