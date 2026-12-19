# alpha-trend-catcher — SILENT_FAILURE
**Review:** 2026-12-19 (re-evidence, hermes-deepseek-flash-psc). Own-endpoint newest completed main run.
**Run:** [50486050997](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/50486050997) — `schedule`, `success`, created 2026-12-19 07:14:31 EST
**Verdict:** SILENT_FAILURE (held)

**Deciding runtime lines**

```
2026-12-19T13:53:03.0314175Z   [supertrend_pullback_4h] No signals
2026-12-19T13:53:03.0314327Z   [ema_stack_momentum_4h] No signals
2026-12-19T13:53:03.0314474Z   [donchian_trend_rider_4h] No signals
2026-12-19T13:53:03.0314626Z   [keltner_trend_squeeze_4h] No signals
2026-12-19T13:53:03.0980252Z Post job cleanup.
```

**Assessment.** Clean zero-signal scan (`##[error]` 0), but structurally silent:
the schedule always runs `mode=scan`, the only commit step is gated
`if: steps.mode.outputs.mode == 'backtest'`, and there is no artifact step — a live
signal in scan mode leaves the runner unpersisted (prior runs 48712238165/48996382739).
Live-main YAML this tick is byte-identical to the corpus copy (sha256 9108835e…).

**Next run must show:** scan mode persisting its output (file + commit, or an
artifact upload). Another green zero-signal scan does not clear this.

Full evidence: `reviews/2026-12-19-run-50486050997-recheck.md`
