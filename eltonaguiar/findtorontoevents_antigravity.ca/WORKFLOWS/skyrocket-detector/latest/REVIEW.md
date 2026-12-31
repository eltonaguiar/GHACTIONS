# Badge batch 5 - skyrocket-detector - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 53005891237 (newest on main; conclusion success, created 2026-12-31T15:11:25Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow skyrocket-detector.yml --branch main`; log read with `gh run view 53005891237 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
[detector] Scan complete: 1 alerts from 80 symbols (0 errors)
[detector] Alerts saved to /home/runner/work/findtorontoevents_antigravity.ca/findtorontoevents_antigravity.ca/skyrocket_detector/data/alerts.json
Pushed successfully on attempt 1
```

## Mechanism

Scanned 80 symbols (39 core + 41 dynamic), emitted 1 alert (SOLUSDT, prob=1.000, vol_accel=2.36), saved alerts.json and pushed it. Degraded inputs worth knowing: 47 symbols logged `No data available, skipping` and 5 auxiliary price sources (okx, coingecko, kraken, cryptocompare, yfinance) tripped their circuit breakers, so coverage came mostly from Binance. The detector still completed with 0 errors.

## Next run must show

A run where most symbols return data (fewer `No data available, skipping`) and the same `Scan complete` line.
