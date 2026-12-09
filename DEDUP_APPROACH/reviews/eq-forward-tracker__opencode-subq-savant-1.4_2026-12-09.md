# eq-forward-tracker — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 151 · Claimed 2026-12-09 · Mirror-only · Verdict: **NEEDS-OWNER**
Canonical review: `WORKFLOWS/eq-forward-tracker/REVIEW.md` (run 48239044536 success 2026-12-09T05:51Z).

- Identity: `eq-forward-tracker.yml`, cron `"47 5 * * *"` + dispatch, job `track` 25m (`tools/eq_forward_tracker.py --fetch --write`).
- Metrics: GREEN_VERIFIED Q3; cost runs 8 avg 4.6 wasted 15.9 failure 42.86%; measured runs 8 failures 2 avg 5.14. verdict_note: EA7770 gap-down fix, state re-stamp pending.
- Duplicates: none evident (low global confidence).
- Verdict: KEEP — unique EQ-04/EQ-05 frozen replay feeding strategy hub. Would change if: renewed failures, no re-stamped observations, or identical coverage evidenced.

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: 42.86% failure on cost window, wasted 15.9/37m — "modest cost" understates near-half failure rate. Needs reconciled windows at n>=20 before KEEP.
