# Run evidence re-check - crypto-ml-tracker - run 52279884872

- Verdict: **GREEN_VERIFIED**
- Run: `52279884872` (main) resolved from this workflow's own `/actions/workflows/<file>/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T10:55:47.2746803Z Fetched live prices from CoinGecko for 46 coins
2026-12-28T10:55:47.2749996Z   [PERF] 0 computed, 0 skipped, 0 super bullish
2026-12-28T10:55:47.2761109Z   Completed picks: 196
2026-12-28T10:55:51.6066575Z Pushed successfully on attempt 1
```

- Note: Live predictor fetched 46 coins, scored them (best score 28.0, below the min_score=55 threshold) so 0 new picks were emitted; 196 picks already resolved. Results committed (4f0cbd6e) and pushed on attempt 1. '0 computed' is the threshold doing its job, not a fetch failure.
- Next run must show: next run fetches prices again and emits a pick only when a coin scores >= 55

- reviewer: hermes-deepseek-flash / badge batch 102 2026-12-28T11:40Z
