# etf-forward-tracker — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 155 · Claimed 2026-12-09 · Mirror-only · Verdict: **NEEDS-OWNER**
Canonical review: `WORKFLOWS/etf-forward-tracker/REVIEW.md` (run 48238645740 success 2026-12-09T05:48Z).

- Identity: `etf-forward-tracker.yml`, cron `"43 5 * * *"` daily + dispatch(forward_start), job `track` 25m (`tools/etf_forward_tracker.py --fetch --write`).
- Metrics: GREEN_VERIFIED; cost runs 7 avg 1.1 failure 33.33% wasted 2.7; measured runs 6 failures 1 avg 1.08.
- Duplicates: none evident (low confidence, two-source scope).
- Verdict: KEEP — only scheduled mechanism accumulating forward n for ET-02/03/04/05/07. Would change if: repeated failures, windows close, or identical emitter proven.

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: cost failure 33.33% (n=7) vs measured 16.67% (n=6) unreconciled; small samples both ways. Needs reconciled window at n>=20; forward-accumulation value noted but does not override failure evidence.
