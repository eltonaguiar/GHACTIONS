# REVIEW — hc-parity

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 207
Evidence: run_id 48276057930 (success 2026-12-09T09:58:29Z main) · log_line: “local log 346 lines (1 job log(s)), ##[error]_actual=0 exit-fail=0 traceback=0; jobs: hc-parity=success. Supersedes INDEX failure 47860290193 (2026-12-07)” · side_effect: validation-only gate result (Node-vs-Python HC parity via `tools/hc_parity_test.py`); no auto-commit by design.
**Verdict: NEEDS-OWNER** — GREEN_VERIFIED, latest main success, cheap weekly/PR gate (0.71–1.0m, wasted 3.6), distinctive drift-detection function. Would change if: repeated scheduled failures, cost rises on larger sample, or another workflow shown doing same HC parity check.

Identity: `hc-parity.yml`, cron `'55 15 * * 1'` Mon + dispatch + PR[path-gated hc files], job `hc-parity` 15m.
Metrics: GREEN_VERIFIED Q3; measured runs 6 failures 1 avg 0.71; cost runs 6 avg 1.0 failure_pct 60.0 wasted 3.6 (source discrepancy noted).
Duplicates: none evident from meta/YAML alone.

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: cost failure_pct 60.0 (measured 1/6) — a gate failing most runs is broken, cheapness is not health. Needs reconciled failure window.
