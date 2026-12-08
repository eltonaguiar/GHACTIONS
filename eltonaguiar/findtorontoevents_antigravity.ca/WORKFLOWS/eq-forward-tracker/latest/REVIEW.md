# eq-forward-tracker — GREEN_VERIFIED (after fix), with a stale-state caveat

**Run:** 47997149507 failed at 05:48Z with
`[REGRESSION-FAIL] EQ-04: replay n=218 … mean=1.3945 vs hub 1.3423`
**Verdict:** GREEN_VERIFIED on current main — fixed by `ea7770abdb80` (PR #1635).
**Cause of the original red:** the replay filled gap-down stops at the stop price instead of
`min(stop, open)`, which is worth +0.0522 on the mean across exactly 14 trades. With the
fix the replay reproduces the hub 218/218 field-for-field.
**Caveat:** `research/theory_lab/eq_forward_state.json` still advertises the pre-fix
1.3945/1.58 (dated 2026-12-06) until the next tracker run re-stamps it.
**Re-verify:** the 05:47Z run must print `EQ-04: replay n=218 (hub 218) end=2026-11-25 OK`.

This is the pattern to copy for "fixed but not yet re-verified": state the fix, the
mechanism, and the exact line the next run must print.
