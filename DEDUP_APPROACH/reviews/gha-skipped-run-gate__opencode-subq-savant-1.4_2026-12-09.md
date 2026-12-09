# gha-skipped-run-gate — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 195 · Claimed 2026-12-09 · Mirror-only · Verdict: **KEEP**
Canonical review: `WORKFLOWS/gha-skipped-run-gate/REVIEW.md` (run 48324587495 success 2026-12-09T14:32Z).

- Identity: `gha-skipped-run-gate.yml`, cron `'21 */2 * * *'` + dispatch, job `gate` 15m (`tools/gha_skipped_latest_gate.py`).
- Metrics: GREEN_VERIFIED Q4; cost runs 22 avg 2.9 failure 9.09% wasted 5.8; measured runs 13 failures 0 avg 2.74.
- Duplicates: none evident; gha-failure-digest is exit-0 reporter on matching cadence — complementary gate, low duplicate confidence.
- Verdict: KEEP — distinct failing-gate gap. Would change if: sustained false-positive skips or combined digest/gate supersedes it.
