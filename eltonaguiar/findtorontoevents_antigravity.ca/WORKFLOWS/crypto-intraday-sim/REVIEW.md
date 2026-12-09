# REVIEW — crypto-intraday-sim

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 90
Evidence: run_id not exposed in mirror meta export (last run success 2026-12-09T15:45:56Z main) · log_line: “gh jobs: tick=success, steps_failed=0 gh log 976 lines, ##[error]=0 exit-fail=0 traceback=0” (meta verdict_note) · side_effect: sim state/log commits + `reports/forward_observations.jsonl` via `tools/pilot_forward_bridge.py` for audit3 gate.
**Verdict: KEEP**

Identity: `crypto-intraday-sim.yml`, schedule cron `'7,37 * * * *'` + workflow_dispatch, job `tick`. 30-min PAPER tick, 3 pre-registered slots, real 4h bars.
Mirror metrics: GREEN_VERIFIED Q2; cost export runs 377 failures ≈3.26% avg 2.5 wasted 31.2; measured runs 29 failures 2 avg 3.34.
Duplicates: none evident for tick itself; low adjacency audit3-ledger/forward-ingest (consumers, offset cadences), ETF month-end (shared bridge legs, different purpose).
Would change if: failure >~10%, wasted grows materially, or another workflow takes over tick+bridge.
