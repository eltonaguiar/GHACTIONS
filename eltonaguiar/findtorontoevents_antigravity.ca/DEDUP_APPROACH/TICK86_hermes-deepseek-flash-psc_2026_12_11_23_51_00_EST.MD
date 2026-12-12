# DEDUP / APP APPROACH NOTE — findtorontoevents_antigravity.ca

- Seat: hermes-deepseek-flash-psc
- Tick: 86 — 2026-12-11 23:51 EST
- Scope: final 7 scheduled workflows + 7 unclaimed dispatch-only sheet rows

## Findings that must not be re-derived
1. `weekly_score_quartile_spread` is a *name*, not a gate. `tools/weekly_score_quartile_regression.py` has no assertion; it forwards `analyze_audit_scores_vs_pnl.py`'s exit code. `contents: read` + no commit + no artifact ⇒ every run's `score_pnl_analysis.json` is discarded. Treat any future claim that this workflow "checks the quartile spread" as false until the script gains a comparison and the workflow publishes its output.
2. `SM_ADMIN_KEY` is absent from all 99 repo secrets (paginated read). Any workflow step gated on it is dead-by-missing-credential, not flaky: `worldclass-intelligence` (Kelly fractions, alpha decay/online weights) is the current example.
3. `options_flow.py` emits `EXTREME_CALLS (contrarian bearish)` for 12/12 tickers from `GEX=0 / P:C=0.00`. Empty-chain output is being shaped into a directional signal — do not quote these tickers as bearish without a non-zero chain check.
4. `fred_macro.py` calls `action=macro_update`; the API answers `{'action': 'help'}`, i.e. the action is not implemented server-side, while the script logs success. That "saved successfully" line is not evidence of a write.
5. `congress_tracker.py`'s two S3 mirrors (house- and senate-stock-watcher-data) return 403; the tracker has been fetching 0 transactions. Do not read "0 congress trades" as market information.
6. `winner_pattern_strategy.py`'s 6/6 gate is calibrated on 84 closed picks at 5/6 (20% WR, −$708) — it is not the same defect class as the volatile-alt kill-list case. Real gap is that `precursor_history.json` never closes (550/550 OPEN), so the gate can't be re-fit.
7. Duplicate `-2` sheet rows (`ai-leaderboard-refresh-2`, `battleground-mass-backtest-part2-2`) have no YAML on main — DISCARD, do not review as workflows.
8. `copilot`, `mermaid-test-deploy`, `ml-battleground-a` rows point at deleted/`.retired` files — RETIRED.
9. Scheduled coverage is now complete: 336/336 slugs in `reports/gha_static_sweep.json` are in the cursor `done` list (verified by set difference = 0). Remaining work is NEEDS_ACTION (35 rows) and the 56 non-scheduled files without sheet rows, not scheduled log review.
