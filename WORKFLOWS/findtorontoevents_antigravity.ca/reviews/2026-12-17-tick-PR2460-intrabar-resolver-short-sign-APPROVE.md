# Tick 2026-12-17 20:05 EST - PR #2460 review

**PR:** #2460 `fix(resolver): direction-aware pnl_pct (winning SHORT was booked negative)`
**Verdict:** APPROVE (posted as COMMENTED review)

## Claim
`intrabar_resolver._result` computed `pnl_pct = (price-entry)/entry` with no direction, so a
SHORT exiting below entry (a win) booked a negative pnl. The PR threads `direction=side` into
each `_result` call and negates the move for SHORT.

## How it was verified (re-derived)
- origin/main source read: `_result` is sign-blind; `side` is already normalized to LONG/SHORT
  at the top of `first_touch`, so passing it through is correct.
- Production consumers: only `tools/emit_observe_pods.py` and `tools/pilot_forward_bridge.py`
  import the module; both use `stamp_pick`, which never reads `pnl_pct` (copies outcome/price/
  timestamp). No consumer re-signs -> no double-sign. Body claim holds.
- `pytest tests/test_intrabar_resolver.py` at PR head: 12 passed.
- Regression proof: the SAME new tests against origin/main's resolver -> 3 failed
  (short_tp got -4.0, short_stop got 4.0, short_time got -2.0). Tests genuinely catch the defect.
- Logic: SHORT TP(+), SHORT STOP(-), gap-through uses open and still signs correctly, LONG unchanged.

## CI
All required checks pass except one `guard` job on self-hosted `gx10-runner-3`:
`can't open file .../tests/test_protected_path_guard.py: No such file or directory`. That file
exists on both main and the PR head and the PR does not touch it -> an incomplete self-hosted
checkout, unrelated to this diff (same workflow green on neighbouring runs).

## Not done
- Did not merge (owner's call; APPROVE only).
- Did not review #2457 or #2460-adjacent #2458 (done last tick).

## Also resolved this tick (no write needed)
- Known-unfixed defect run 48573585478 ('Deploy Rise of the Claw Dashboard', 2026-12-10) is
  fixed on main by 8eb0befa (#2103) and 896beed8 (#2113, Twirp artifact-index retry). All 15
  recent runs of deploy-riseoftheclaw.yml are green.
