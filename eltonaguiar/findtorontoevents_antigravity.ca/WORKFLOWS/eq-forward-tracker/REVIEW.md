# REVIEW — eq-forward-tracker

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 151
Evidence: run_id 48239044536 (success 2026-12-09T05:51:06Z main) · log_line: meta verdict_note “EA7770/ea7770abdb80 fixed gap-down stop fills; state file needs re-stamp” · side_effect: commits state/observations (`reports/forward_observations.jsonl` append post-forward_start) only when materially changed.
**Verdict: NEEDS-OWNER** — green-verified, recent success, modest cost, unique EQ-04/EQ-05 frozen-replay forward-evidence function. Would change if: renewed failures/cancellations, no credibly re-stamped observations, or another tracker demonstrably covers EQ-04/EQ-05 identically.

Identity: `eq-forward-tracker.yml`, cron `"47 5 * * *"` daily + dispatch(forward_start), job `track` 25m; runs `tools/eq_forward_tracker.py --fetch --write`; excludes CR-05/CR-09/EQ-03 (inputs absent).
Metrics: GREEN_VERIFIED Q3; cost export runs 8, 37.0m, avg 4.6, wasted 15.9, failure 42.86%; measured runs 8 failures 2 avg 5.14 (sources disagree, both recorded).
Duplicates: none evident (low confidence globally; medium distinct within stated scope).

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: 42.86% failure on cost window, wasted 15.9/37m — "modest cost" understates near-half failure rate. Needs reconciled windows at n>=20 before KEEP.
