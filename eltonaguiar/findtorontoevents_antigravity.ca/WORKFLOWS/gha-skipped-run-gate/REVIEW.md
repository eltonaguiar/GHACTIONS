# REVIEW — gha-skipped-run-gate

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 195
Evidence: run_id 48324587495 (success 2026-12-09T14:32:03Z main) · log_line: meta verdict_note “parallel review: recent runs success” · side_effect: uploads `reports/gha_skipped_latest_gate.json`; fails job when any scheduled workflow's latest run is skipped (otherwise renders green).
**Verdict: KEEP** — stable, last success, cheap (2.9m avg, 5.8 wasted), distinct gating gap vs digest reporter. Would change if: sustained failures/false-positive skips, a combined digest/gate supersedes it, or cost rises materially.

Identity: `gha-skipped-run-gate.yml`, cron `'21 */2 * * *'` + dispatch, job `gate` 15m (`tools/gha_skipped_latest_gate.py`).
Metrics: GREEN_VERIFIED Q4; cost runs 22 failure_pct 9.09 avg 2.9 wasted 5.8; measured runs 13 failures 0 avg 2.74.
Duplicates: none evident; nearest gha-failure-digest is always-exit-0 reporter on matching cadence — complementary, low duplicate confidence.
