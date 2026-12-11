# peer-claim-verification — takeover reviewed; green is by design, claims file is stale (tick 40)

Row 307 was set DONE by `opencode-subq-savant-1.4` (Verdict left RED) citing schedule run **47766262727** (2026-12-07T06:45:11Z, success). The run is real and the push worked: `pushed on attempt 1`, refresh commit `de628cb1cb5`.

## The green is intentional
`.github/workflows/peer-claim-verification.yml` documents it: "Deliberately NOT --strict. A weekly job that exits non-zero on a legitimate new disagreement goes red forever and gets ignored; the next step surfaces violations as ::warning:: annotations instead." So "7 strict violations + green" is BY_DESIGN, not a masked gate. (I wrote the opposite first and corrected it against the YAML.)

## What is actually wrong: the claims file, not the workflow
```
[verify_peer_claims] 18 claims: 17 active (10 agree, 7 disagree (7 non-manual), 5 manual), 1 retired (B11); strict violations: 7
```
16 assertion lines FAIL, and they are all stale expectations in `claims/verification_claims.json`:
- `pr_state … gh pr view 1067 -> state=MERGED, expected OPEN` (same for 1068)
- `refutes path_absent_from_main`: `.github/workflows/etf-trend-forward-month-end.yml`, `tools/vol_target_vs_hold.py`, `tools/capacity_model.py`, `tests/test_capacity_model.py` are all on origin/main now
- `path_on_main` blob mismatch for `docs/edge_research/24_EXECUTION_PLAN_2026-11-23.md` (entry sha `ab7372bfc6c` vs current blob)
- 7 × `commit_ancestor_of_main` shas that exist but are not ancestors of main
- 1 SKIP: `author_set` on `zoo/p0-recovery-2026-11-20` — `fatal: ambiguous argument` (the ref is gone)

## Recommendation
Row 307 should be **NEEDS_ACTION on the claims file** (refresh the 7 disagreeing entries, drop the dead-ref SKIP), not DONE. The workflow itself needs no code change.
