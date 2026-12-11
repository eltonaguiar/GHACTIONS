# Evidence: alpha-trend-catcher — SILENT_FAILURE
**Review:** 2026-12-11, in-parent batch F (badge-only greens), adjudicated from the run log.
**Run:** [48712238165](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/48712238165) — `schedule`
**Verdict:** SILENT_FAILURE

**Deciding runtime line**

```
2026-12-11T04:19:22.9556537Z   [ema_stack_momentum_4h] SELL AVAX-USD @ 5.654 (conf=0.6, RR=1.55)
```

**Corroborating lines**

```
2026-12-11T04:19:22.9555423Z Loaded 10 symbols
workflow .github/workflows/alpha-trend-catcher.yml gates its only commit step on if: steps.mode.outputs.mode == 'backtest', so scan mode (the only mode the schedule ever uses) writes nothing
```

**Assessment.** computed one live signal (SELL AVAX-USD) and then ended at 'Post job cleanup' -- no save line, no commit, no artifact. The workflow commits only in backtest mode, so every scheduled run produces output that is discarded while the badge stays green.

**Next run must show:** either a persisted artifact (a file plus commit/push) or an explicit '0 signals' line that proves the scanner ran with no candidates; printing a signal and exiting 0 is not output.
