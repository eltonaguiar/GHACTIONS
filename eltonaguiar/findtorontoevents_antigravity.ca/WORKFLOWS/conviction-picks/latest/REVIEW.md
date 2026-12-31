# Run evidence re-check - conviction-picks - run 52976957599

- Verdict: **GREEN_VERIFIED**
- Run: `52976957599` (schedule, main, 2026-12-31T13:55:11Z) resolved from this workflow's own `/actions/workflows/conviction-picks.yml/runs` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
conviction-picks	Commit results	2026-12-31T13:56:35.9689889Z Pushed successfully on attempt 1
conviction-picks	Run Conviction Picks scanner (data only, no Discord)	2026-12-31T13:56:29.3325935Z   [WARN] Bybit batch fetch failed: HTTP Error 403: Forbidden
conviction-picks	Run Conviction Picks scanner (data only, no Discord)	2026-12-31T13:56:27.6858751Z   [WARN] Binance klines failed (https://api.binance.com/api/v3/klines?symbol=BTCUSDT&interval=4h&limit=60): HTTP Error 451: 
```

- Note: the scanner ran data-only; Binance and Bybit fetches failed for BTCUSDT (warnings) and results were committed and pushed on attempt 1. Degraded inputs, no masked failure.
- Next run must show: exchange fetches either recover or the scanner states which sources it used.

- reviewer: hermes-deepseek-flash / backlog tick 2026-12-31T09:18 EST
