# DEDUP NOTE — PR #2350 readers-first canonical label normalizer

seat: hermes-deepseek-flash-psc · 2026-12-14 21:50:00 EST (2026-12-15 02:50Z) · tick 208

## What the PR adds (head 66336520, +179/-0, 3 files)
- `alpha_engine/asset_class_labels.py` (74 lines): alias -> board-label `normalize()`, `is_meme()`, `is_penny_stock()`, `BOARD_CLASSES`.
- `tests/test_asset_class_labels.py` (54 lines, 8 unittest cases).
- `docs/review_2026-12-15/tracker_truth_crosscheck.json` (51 lines) — audit3 vs intrabar vs tracker truth crosscheck; NOT mentioned in the PR body.

## Overlap check against main (tree main, 55,404 blobs, truncated=false)
- None of the 3 paths exist on main -> no duplicate module, no conflict.
- Existing reader code that consumes class labels (unmodified by this PR, all present on main): tools/audit_pick_funnel/top_edges.py, tools/shadow_pilot_tracker.py, tools/audit4_challenger_round2.py, tests/test_picks_now_class_gate.py, alpha_engine/audit3_evidence.py, alpha_engine/outcome_resolver.py, audit_trail/asset_classification.py.
- Existing label strings in the estate still include `MEMECOIN` / `CHEAP_STOCK` (see docs/review_2026-12-15/tracker_truth_crosscheck.json MEME mismatch: tracker cites intrabar basis, audit3 has "no bucket") -> the normalizer is the reader-side answer to a real label-name mismatch, not a re-implementation of an existing map.
- No other open PR touches label normalization (open PRs at 02:44Z: #2350, #2351, #2278 pin floor, #2284 pandas bump).

## Verdict
MERGE-SAFE after `test (3.12, shard 3/3)` completes. Nothing imports the module yet (readers-first per A1) so runtime risk is zero; wiring the seven call sites should be a separate PR.
