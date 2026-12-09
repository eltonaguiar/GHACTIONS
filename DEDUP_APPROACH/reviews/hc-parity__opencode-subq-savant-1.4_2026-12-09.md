# hc-parity — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 207 · Claimed 2026-12-09 · Mirror-only · Verdict: **NEEDS-OWNER**
Canonical review: `WORKFLOWS/hc-parity/REVIEW.md` (run 48276057930 success 2026-12-09T09:58Z).

- Identity: `hc-parity.yml`, cron `'55 15 * * 1'` Mon + PR[path-gated] + dispatch, job `hc-parity` 15m, validation-only.
- Metrics: GREEN_VERIFIED Q3; measured runs 6 failures 1 avg 0.71; cost runs 6 avg 1.0 failure 60% wasted 3.6 (source discrepancy noted).
- Duplicates: none evident; unique Node/Python HC parity function.
- Verdict: KEEP — cheap drift gate. Would change if: repeated scheduled failures, cost rises at scale, or duplicate parity check evidenced.

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: cost failure_pct 60.0 (measured 1/6) — a gate failing most runs is broken, cheapness is not health. Needs reconciled failure window.
