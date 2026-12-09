# Review: swing_screener_daily

**Verdict: SILENT_FAILURE** · Run id **48322773466** (schedule, weekdays 14:11, 2.8 min)
## The daily screener does not run
    ##[warning]alpha_engine.swing_screener_runner not found — skipping (opt-in sidecar)
    ##[warning]alpha_engine.swing_screener_runner not found — skipping (opt-in sidecar)
    - screener_outcome: skipped
117,572 chars of log and the product line is `skipped`. The module the workflow calls does not exist in the tree, so a
weekday schedule that exists to screen swing candidates has produced nothing, while concluding success.
## Dimension checks
- **Performance**: 2.8 min spent to reach a skip.
- **Caching**: none, installing `pandas pyarrow yfinance` + `-r requirements.txt` (pyarrow is the big one).
- **Skipped runs**: 20/20 success.
## Why SILENT and not BY_DESIGN
`opt-in sidecar` implies intentional deferral, but nothing in the repo records a decision to disable this screener, and
the workflow still runs on a weekday cron. Either land `alpha_engine/swing_screener_runner.py` or disable the schedule -
a green job that never screens is the worst of both.
