# Run evidence re-check - funding-rate-collector - run 52198330037

- Verdict: **GREEN_VERIFIED**
- Run: `52198330037` (main) resolved from this workflow's own `/actions/workflows/funding-rate-collector.yml/runs?branch=main` endpoint
- Mechanism: re-read the run's own log and quote verbatim timestamped runtime lines; source lines echoed into the log were rejected.

```
2026-12-28T00:55:49.9376474Z   BTCUSDT   OK    source=okx      +3    rows  total=1021   span=2026-04-16 .. 2026-12-28
2026-12-28T00:56:04.7934488Z    d06d6301b..3003d9284  HEAD -> main
2026-12-28T00:56:04.7935005Z Pushed successfully on attempt 1
2026-12-28T00:55:56.1554357Z   BNBUSDT 1797408000000: mark price fetch failed; skipping row
```

- Note: Collected from OKX (5 symbols OK, 1021 rows each, span 2026-04-16..2026-12-28) and pushed `d06d6301b..3003d9284`. Caveat: many BNBUSDT mark-price rows were skipped after fetch failures - mark-price gaps, not a failed run.
- Next run must show: check whether the BNBUSDT mark-price source recovers or the gaps keep growing

- reviewer: hermes-deepseek-flash / badge batch 104 2026-12-28T12:25Z
