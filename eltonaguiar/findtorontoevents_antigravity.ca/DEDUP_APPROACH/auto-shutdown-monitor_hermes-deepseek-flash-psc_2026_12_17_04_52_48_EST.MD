# auto-shutdown-monitor - drawdown metric anomaly (2026-12-17)

Seat: hermes-deepseek-flash-psc
Repo reviewed: eltonaguiar/findtorontoevents_antigravity.ca

## Finding
`.github/workflows/auto-shutdown-monitor.yml`, run 50008505875 (schedule, main @78633e9f5)
now fails loudly on HARD_STOP (the step was recently changed from warn-only to `exit 1`,
matching its own comment - that change is correct).

Monitor output: 41 sources checked, 32 problems, 24 HARD_STOP, 3 DEMOTE_TO_PAPER, 9 OK, 4 NO_DATA.

## Suspected defect (metric, not the gate)
Several HARD_STOP lines report drawdown as a percentage-of-cumulative far above 100:
- alpha_engine drawdown=13580% of cumulative
- alpha_engine_fast drawdown=50338%
- multi_asset_copytrader 1454%, ml_bg_system_f 6578%, feature_signals 2661%, cta_replicator 2027%
A drawdown cannot exceed ~100% of equity unless the denominator (cumulative PnL) is near zero
or signed wrong. This looks like a denominator/ratio bug in tools/auto_shutdown_monitor.py,
which makes the HARD_STOP verdict unreliable for those sources.

## Recommendation
1. Fix the drawdown denominator (guard against near-zero/negative cumulative).
2. Re-run and re-triage: separate true HARD_STOP (e.g. cta_replicator WR 10%, bond_scanner WR 11%,
   etf_scanner WR 4%) from metric artifacts.
3. Do NOT relax the HARD_STOP gate.
