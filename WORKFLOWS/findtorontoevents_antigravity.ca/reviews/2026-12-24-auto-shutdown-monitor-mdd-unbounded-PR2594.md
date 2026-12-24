# 2026-12-24 — Auto-Shutdown Source Monitor: HARD_STOP metric was unbounded and blind (PR #2594)

**Workflow:** `Auto-Shutdown Source Monitor` (`.github/workflows/auto-shutdown-monitor.yml`, `monitor` job)
**Run adjudicated:** `51543867993` / job `159318060558` (2026-12-24T08:17:16Z, `failure`, head `317a4998b`)
**Verdict:** confirmed defect, fix written and verified → PR #2594

## What the runtime log says (not a badge)

```
2026-12-24T08:53:51.4201681Z Auto-Shutdown Monitor — 47 sources checked
2026-12-24T08:53:51.4201963Z Problems: 38
2026-12-24T08:53:51.4202563Z   🔴 alpha_engine_fast  n= 100 WR=33% last10_WR=50% Sharpe=-4.17 [HARD_STOP] | drawdown=50338% of cumulative profits>20%
2026-12-24T08:53:51.4208628Z   🔴 ml_bg_system_f      n= 100 WR=41% last10_WR=50% Sharpe=-1.80 [HARD_STOP] | drawdown=6578% of cumulative profits>20%
2026-12-24T08:53:51.4316418Z ##[error]HARD_STOP sources detected - review the monitor output above
```

The red is *by design* since #2582 made `HARD_STOP` exit 1. The defect is the number
behind it: **28 of 47 sources (60%)** flagged, **23 of 28 values above 100%**, max
**50338%**. A quantity with no upper bound cannot rank risk or support a 20% threshold.

## Root cause

`max_drawdown_pct_of_profits()` divided the peak-to-trough give-back by **peak cumulative
profit**:

```python
dd_frac = (cum - peak) / peak      # peak = best-ever cumulative PnL
```

For any source whose best-ever cumulative PnL is small, `peak → 0` and the ratio explodes.
`alpha_engine_fast`'s peak cumulative profit was ~0.07%, so a routine 34% loss divided out
to 50338%.

Worse, it failed **open**. `alpha_engine` reported `mdd=0.00` — green, no drawdown — while
its compounded equity had fallen **81%** from peak. A cumulative *sum* of returns can sit
below its starting point for the entire window without ever registering a peak-to-trough
decline.

## Fix (PR #2594, branch `fix/auto-shutdown-mdd-bounded-equity`, head `b4b134d6`)

Peak-to-trough drawdown of the **compounded equity curve**, bounded to `[0, 1]`, plus
`MIN_TRADES_FOR_HARD_STOP = 10` closed trades so a 3–5 trade sample cannot fail CI on noise.
JSON keeps the deprecated `mdd_pct_of_profits` key, adds `max_drawdown_pct`;
`max_drawdown_pct_of_profits` still imports as an alias. No workflow YAML changed.

## Verification performed

- Local pytest: `tests/test_auto_shutdown_monitor_drawdown.py`, **8 passed** (Python 3.14 /
  pytest 9.2.0), including the legacy formula shown to exceed **1000×** on the same series.
- Recomputed both formulas against **live** `ejaguiar1_stocks` (168,234 closed picks, 146
  sources, 47 with `COUNT(*)>=50`). Independently reproduced the production run exactly:
  28 HARD_STOP, 23 values >100%, `alpha_engine_fast` = 503.38 (=50338%).
- Re-ran the *patched* script against the same DB: **27 HARD_STOP, 0 values >100%**, top
  line `drawdown=81% of peak equity>20% (n=100)`.
- Verdict corrections the old metric hid: `alpha_engine` 0.00 → 81% (HARD_STOP),
  `kimi_riseoftheclaw_equity_breakout` 0.00 → 98%, `etf_all_strategies` 0.00 → 44%,
  `fx_cot_extremes` 0.00 → 45%.
- False alarms cleared: `forex_copy_trader` 497% → 3.7%, `fx_overnight_reversal` 342% → 2.0%,
  `leveraged_etf_decay` 122% → OK (n=3, below the sample floor).
- Remote blob read back via the contents API and confirmed byte-identical to the verified
  local file (LF-normalized sha256 `6ef4fc8bf1800d62`).

## Not done

- Not merged — no merge performed this tick; PR left open for review.
- The job still exits 1 whenever `HARD_STOP` is present. That is intended (#2582); this PR
  fixes the metric, not the fail-loud behaviour.
- No re-dispatch of the workflow was run, so post-merge CI output is unproven; the
  pre/post evidence is a local execution of the patched script against the production DB.
- Entries 2 (analyst tracker false green) and 4 (DB sync 45 min timeout) from the previous
  tick's digest remain unfixed.
