# REVIEW — etf-forward-tracker

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 155
Evidence: run_id 48238645740 (success 2026-12-09T05:48:16Z main) · log_line: “local log 712 lines (1 job log(s)), ##[error]_actual=0 exit-fail=0 traceback=0; jobs: track=success. Supersedes INDEX failure 47996598990 (2026-12-08, regression gate)” · side_effect: commits `research/theory_lab/etf_forward_state.json` + `reports/forward_observations.jsonl` only when materially changed.
**Verdict: NEEDS-OWNER** — latest green/verified, tiny footprint (1.1m avg, 2.7 wasted), only scheduled mechanism accumulating forward n for ET-02/03/04/05/07; stopping freezes forward windows. Would change if: repeated failures post-48238645740, cost rises, windows close, or another workflow proven to emit same observations idempotently.

Identity: `etf-forward-tracker.yml`, cron `"43 5 * * *"` daily + dispatch(forward_start), job `track` 25m; runs `tools/etf_forward_tracker.py --fetch --write`.
Metrics: GREEN_VERIFIED; cost runs 7 avg 1.1 failure_pct 33.33 wasted 2.7; measured runs 6 failures 1 avg 1.08 (small-sample discrepancy noted).
Duplicates: none evident (low confidence, two-source scope).

## Critic addendum — 2026-12-09
Critic flip 2026-12-09: cost failure 33.33% (n=7) vs measured 16.67% (n=6) unreconciled; small samples both ways. Needs reconciled window at n>=20; forward-accumulation value noted but does not override failure evidence.
