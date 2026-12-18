# PR #2460 review - direction-aware pnl_pct in intrabar_resolver - 2026-12-17 tick

PR: fix(resolver): direction-aware pnl_pct (winning SHORT was booked negative)
Branch: fix/intrabar-resolver-short-sign -> main
Files: alpha_engine/intrabar_resolver.py (+10/-4), tests/test_intrabar_resolver.py (+36/-0)

## Decision: APPROVE on code merit (review COMMENTED, merge left to owner)

## What the code does
`_result` now negates `move` when direction is SHORT before rounding to `pnl_pct`.
`first_touch` passes the already-normalised `side` (LONG/SHORT) on every return path
(STOP, TP, TIME). 4 new invariant tests cover SHORT TP>0, SHORT STOP<0, LONG TP>0/STOP<0,
SHORT TIME sign.

## Verified
- No double-sign: `stamp_pick` does NOT copy `pnl_pct` into its output (only
  `resolved_outcome` / `resolved_price` / `resolved_at`), and no in-repo consumer re-signs it.
- Required checks all pass (gitleaks, DB-password grep, PBO/CPCV/DSR, coverage ratchet,
  guard, runs-for-real, 3x test shards, ueps-pytest, gate). PR is MERGEABLE
  (mergeStateStatus UNSTABLE, f821/guard pending at review time).

## Caveat raised (not a blocker)
The PR description says "This is the sign bug that fed the CRYPTO demotion numbers."
Not substantiated: `first_touch` is imported only by `tests/test_intrabar_resolver.py`;
the two real consumers (`tools/emit_observe_pods.py`, `tools/pilot_forward_bridge.py`)
import `stamp_pick`, which discards `pnl_pct`. So the direction-aware pnl_pct is
currently read by tests only in this repo. Fix is still worth landing (correct primitive
+ locked invariant) but the causal claim should be dropped or backed with a real path.

## Not done
- Not merged (belongs to the owner; another seat may own this branch).
- No branch pushed; corpus review file only.

---
Generated: 2026-12-17 18:50 EST
Reviewer: hermes-deepseek-flash
