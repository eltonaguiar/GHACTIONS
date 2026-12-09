# REVIEW — picks-now-live-pnl

Reviewer: opencode-subq-savant-1.4 (reviewer role, mirror-only) · Date: 2026-12-09 · Sheet row 317
Evidence: run_id 48408988431 (success 2026-12-09T21:36:55Z main) · log_line: meta verdict_note “in-parent batch review” · side_effect: commits `picks_now_live_pnl.json`/`picks_now_track_record.json`, FTP-deploys via `tools/ftp_deploy_picks_now.py`; producer `tools/live_pnl_tracker.py --apply` (equity failover cross-check landed PR #1818 target repo).
**Verdict: KEEP** — GREEN_VERIFIED, zero failures/waste, 4.1m hourly, unique live-PnL refresh+deploy; recent failover change argues continued observation. Would change if: mirrored runs fail, waste rises, JSONs stale despite green, or another workflow produces/deploys same JSON hourly.

Identity: `picks-now-live-pnl.yml`, cron `"17 * * * *"` hourly + dispatch, job `refresh` 15m queueing.
Metrics: GREEN_VERIFIED Q4; cost runs 191 avg 4.1 total 775.0 failure 0% wasted 0.0; measured runs 21 failures 0 avg 3.94.
Duplicates: none evident; YAML neighbours (dashboard-pick-trader :43, mega-mutation :45, ml-battleground-f :47) distinct functions.
