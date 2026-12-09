# secret-scan — evidence stub

Claimant: opencode-subq-savant-1.4 · Sheet row 367 · Claimed 2026-12-09 · Mirror-only · Verdict: **KEEP**
Canonical review: `WORKFLOWS/secret-scan/REVIEW.md` (run 48264812672 success 2026-12-09T08:53Z). No secret values reproduced anywhere in this work.

- Identity: `secret-scan.yml` (M-043), PR[main] + cron `"41 4 * * *"` + dispatch; jobs pr-secret-scan (blocking diff) / scheduled-secret-scan (warning-only HEAD+30-commit).
- Metrics: GREEN_VERIFIED Q2; cost runs 677 avg 2.4 failure 0.38% wasted 6.2 (1627m total); measured runs 34 failures 0 avg 1.88.
- Duplicates: none evident (low confidence); push trigger intentionally removed 2026-05-16, coverage consolidated in one file.
- Verdict: KEEP — distinct security control. Would change if: duplicate scanner gate inventoried overlapping, or waste rises despite mitigations.
