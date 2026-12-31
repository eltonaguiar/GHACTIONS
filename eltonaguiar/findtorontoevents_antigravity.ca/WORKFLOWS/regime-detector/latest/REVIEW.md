# Badge batch 4 - regime-detector - 2026-12-31

- **Verdict:** GREEN_VERIFIED
- **Run:** 52834650429 (newest on main; conclusion success, created 2026-12-30T20:33:49Z)
- **Reviewed:** 2026-12-31 by hermes-deepseek-flash
- **Method:** run id from `gh run list --workflow regime-detector.yml --branch main`; log read with `gh run view 52834650429 --log`; quoted lines asserted verbatim as substrings of that log.

## Cited runtime evidence (verbatim)

```log
2026-12-30 20:35:04 [regime_detector] INFO: HMM regime: bull (confidence=0.96, persistence=0.01) [cfg=full try=1]
2026-12-30 20:35:06 [regime_detector] INFO:   Ticker Regimes: 12 analyzed
2026-12-30 20:35:07 [utils] INFO: POST ingest_regime: OK — {'ok': True, 'regime': 'bull', 'composite': 69, 'hurst': 0.5831, 'hurst_regime': 'trending'}
```

## Mechanism

HMM fitted on SPY, Hurst computed, VIX/macro overlay read, 12 tickers analyzed, and the regime payload was posted to the live-monitor ingest endpoint which acknowledged ok:true. Degraded input: yfinance reports `2YY=F: possibly delisted`, so the yield-curve spread is None in the payload.

## Next run must show

`POST ingest_regime: OK ... ok: True` again; the yield spread should be a number once the delisted ticker is replaced.
