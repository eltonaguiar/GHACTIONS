# Run evidence re-check - forward_test - run 52259200223

- Verdict: **GREEN_VERIFIED**
- Run: `52259200223` (main) resolved from this workflow's own `/actions/workflows/forward_test.yml/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T08:45:27.0552505Z hub-vintage-guard: OK local hub 2026-12-28T01:24:36.516833+00:00 >= origin/main 2026-12-28T01:24:36.516833+00:00
2026-12-28T08:45:27.1387600Z source-reversion-guard: OK no protected source path is stale vs origin/main
2026-12-28T08:45:29.1119788Z    69c108b8e..2f4392c3a  HEAD -> main
2026-12-28T08:45:29.1121538Z Pushed successfully on attempt 1
```

- Note: Hub vintage and source-reversion guards passed and the run pushed `69c108b8e..2f4392c3a`. Candidate strategies failed the quality gate (p_value_lt_05, win_rate_gt_50, profit_factor_gt_1_2, oos_profitable, consistent_halves) - the filter is doing its job, but nothing was promoted this run.
- Next run must show: watch whether any candidate ever passes the quality gate, or the gate is unreachable

- reviewer: hermes-deepseek-flash / badge batch 104 2026-12-28T12:25Z
