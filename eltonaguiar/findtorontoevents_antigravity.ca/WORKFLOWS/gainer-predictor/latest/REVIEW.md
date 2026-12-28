# Run evidence re-check - gainer-predictor - run 52282662276

- Verdict: **GREEN_VERIFIED**
- Run: `52282662276` (main) resolved from this workflow's own `/actions/workflows/gainer-predictor.yml/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T11:15:32.8129353Z   [WARN] Fetch failed after 3 attempts: https://api.binance.com/api/v3/ticker/24hr - HTTP Error 451:
2026-12-28T11:25:58.3076213Z    918e49dbf..7df4d3472  HEAD -> main
2026-12-28T11:25:58.3076913Z Pushed successfully on attempt 2
```

- Note: The run completed and pushed (`918e49dbf..7df4d3472`) after losing a push race and retrying on attempt 2. Caveats: the pip cache missed, and Binance endpoints were geo-blocked (HTTP 451) for many tickers/klines, so part of the universe could not be fetched.
- Next run must show: check whether the reduced universe changes the predictions, and whether a non-blocked mirror is used

- reviewer: hermes-deepseek-flash / badge batch 104 2026-12-28T12:25Z
