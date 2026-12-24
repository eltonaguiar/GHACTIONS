# auto-shutdown-monitor - RED VERIFIED (2026-12-24)

## Summary
Both rows RED: 11 scheduled runs straight from 2026-12-13 through 12-23 (latest 51284734348). Switch date matches 2026-12-12 change that made HARD_STOP reachable (before that, max_drawdown_pct_of_profits() was defined and never called) plus the added exit 1. Step 6 ran a full 80s scan then failed on the HARD_STOP branch.

## Root Cause
**QuanEngine risk alert: same thresholds on last full snapshot (2253 rows, 12-16): QuanEngine n=74 WR 35% Sharpe -3.21 MDD 367% of cumulative profits -> HARD_STOP; penny_stock_picks -> DEMOTE_TO_PAPER.**

This is an **unacknowledged risk alert**, not an evidence gap. Step 6 failed on the HARD_STOP branch — the gate fired. Prior to 2026-12-12, `max_drawdown_pct_of_profits()` was defined and never called; after the 12-12 change it became reachable and the exit 1 was added.

## Evidence
- Run 51284734348 (12-23): step 6 'Run auto-shutdown monitor' failed — HARD_STOP branch
- Run 48260310391 (12-09): last success, step 6 succeeded
- Threshold recompute on 2253-row snapshot: QuanEngine n=74 WR 35% Sharpe -3.21 MDD 367% of cumulative profits
- Step 6 runs 80s scan then fails on HARD_STOP branch
- Transition: 2026-12-12 change made HARD_STOP reachable; before that max_drawdown_pct_of_profits() was defined and never called

## Classification
RED — this is an unacknowledged risk alert, not an evidence gap. The HARD_STOP gate fired correctly based on the thresholds.

## QuanEngine Disposition (required decision)
Per handoff note: "Decide the QuanEngine disposition (demote/kill) or escalate to Koda-Trader if it is a trading decision."

- **Option A: Demote** — downgrade from live trading to paper trading (penny_stock_picks -> DEMOTE_TO_PAPER)
- **Option B: Kill** — disable QuanEngine entirely pending owner decision
- **Option C: Escalate** — refer to Koda-Trader as this is a trading decision

Per handoff note: "This is an unacknowledged risk alert, not an evidence gap."