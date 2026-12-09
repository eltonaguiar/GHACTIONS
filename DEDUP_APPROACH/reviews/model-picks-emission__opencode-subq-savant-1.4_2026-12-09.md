# model-picks-emission — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 263 · Claimed 2026-12-09 · Mirror-only · Verdict: **NEEDS-OWNER**
Canonical review: `WORKFLOWS/model-picks-emission/REVIEW.md` (run 48204853860 success 2026-12-09T01:28Z).

- Identity: `model-picks-emission.yml`, cron `"26 1 * * *"` daily + dispatch, job `emit` 20m (finpredict-v4 emit → merge → DB → live_pnl_tracker).
- Metrics: GREEN_VERIFIED; cost runs 9 failure 33.33% avg 3.4 wasted 10.3; measured runs 3 failures 0 avg 3.75.
- Duplicates: none evident; unique emitter path/output, offset cron by design.
- Verdict: KEEP — unique daily tactical emission+DB/PnL refresh. Would change if: export failure persists at scale, owner confirms superseded, or same payload emitted elsewhere.

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: cost failure 33.33% (n=9) vs measured 0/3 unreconciled — recent-window cherry-pick. Needs reconciled window at n>=20.
