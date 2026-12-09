# REVIEW — regime-terminal

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 351
Evidence: run_id not exposed in mirror meta export (last run success 2026-12-09T15:43:30Z main) · log_line: meta verdict_note “10 recent schedule runs all success; SAFE_PUSH_BUDGET_SEC=240 fix confirmed in yaml. P3.” · side_effect: commits `regime_state.json`, `active_signals.json`, `.regime_cache.json`, `alpha_engine/data/hmm_regime.json` via `regime_terminal.live_regime`/`regime_bridge`.
**Verdict: KEEP**

Identity: `regime-terminal.yml`, schedule cron `'36,6 * * * *'` + workflow_dispatch, job `regime-scan`.
Mirror metrics: GREEN_VERIFIED Q2; measured runs 29 failures 4 (13.79%) avg 3.2m; cost export runs 389, minutes 1248.0, wasted 117.1, failure_pct 9.38.
Duplicates: none evident (low confidence a duplicate exists); unique producer.
Would change if: recent runs regress, or another workflow shown producing same outputs on same cadence.
