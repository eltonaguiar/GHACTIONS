# Review: alpha-weekly-validation

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 50744967201 (2026-12-21 01:41:33 EST)
**Verdict: GREEN_VERIFIED (risk metrics + rolling walk-forward computed and committed; verdict is UNSTABLE)** · batch 94

## Evidence

```
2026-12-21T09:15:06.4419522Z [risk_metrics] Saved to /home/eaguiar2015/runner-b/_work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/alpha_engine/data/risk_metrics.json
2026-12-21T09:15:06.7242075Z [rolling_wf] Loaded 5893 intrabar-honest rows from DB
2026-12-21T09:15:06.7246957Z   Verdict               : UNSTABLE: < 60% of windows pass -- performance is not consistent
2026-12-21T09:15:06.9612947Z [main e9db84d0] Weekly validation: risk metrics + IC + rolling walk-forward [skip ci]
```

## What it did

Job `weekly-validation` ran on the self-hosted runner (runner-b) 09:12:27Z -> 09:15:13Z (2m46s), all steps success. It computed risk metrics (Sortino annualised -3.62, realistic Sharpe -0.108, IC predictive YES), ran the rolling walk-forward over 5893 intrabar-honest rows, and committed `e9db84d0` with `risk_metrics.json`, `precision_recall_report.json` and `walk_forward_rolling_report.json`.

## Caveat

- The verdict is **UNSTABLE** (WR mean 0.369, PF mean 1.17, only <60% of windows pass) - green means the measurement ran, not that the strategies are stable.
- The run was created 06:41Z but its job only started 09:12Z: ~2h31m queued on the self-hosted runner. Weekly cadence, so the cost is low, but the queue wait is real.
- `meta.json.last_completed_run` still cites the previous run 49230723960 (2026-12-14); this review cites the live latest run.

## Next run must show

A new commit from the 2026-12-28 tick, with the same report files and the verdict recomputed (not carried over).
