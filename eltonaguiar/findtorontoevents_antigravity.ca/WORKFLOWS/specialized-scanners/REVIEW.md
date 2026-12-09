# REVIEW — specialized-scanners

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 384
Evidence: run_id 48410861605 (success 2026-12-09T21:38:34Z main) · log_line: meta verdict_note “parallel review: recent runs success” · side_effect: commits three `*_picks.json` outputs via safe_push.sh (rocket/short-dominant/TSMOM engines, each non-fatal on failure).
**Verdict: KEEP** — GREEN_VERIFIED, zero failures/waste, cheap 3.8m, explicitly load-distributed offset from main scanner with distinct three-engine scope. Would change if: another workflow shown producing same three JSONs overlapping, or failures/waste rise materially.

Identity: `specialized-scanners.yml`, cron `"32 1,5,9,13,17,21 * * *"` 4-hourly + dispatch, job `run-scanners` 15m.
Metrics: GREEN_VERIFIED; cost runs 49 avg 3.8 total 184.0 failure 0% wasted 0.0; measured runs 9 failures 0 avg 3.75.
Duplicates: none evident (low confidence, mirror-only).
