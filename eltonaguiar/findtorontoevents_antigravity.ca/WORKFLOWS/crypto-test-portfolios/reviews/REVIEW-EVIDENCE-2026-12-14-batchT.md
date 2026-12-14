# crypto-test-portfolios — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 49188407309 (schedule, attempt 1, 2026-12-14T00:57:21Z, Crypto Test Portfolios)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T04:01Z

## Cited log lines

```
2026-12-14T01:04:48.6265856Z   Got prices for 0 symbols
2026-12-14T01:04:48.6266441Z   Got klines for 0 symbols
2026-12-14T01:04:48.6267010Z   Got 7d returns for 0 symbols
2026-12-14T01:04:55.6761446Z Pushed successfully on attempt 1
```

## What this establishes

The only fresh-data inputs to the portfolio update were empty, yet the workflow committed state and reported success. Valuations published this run are carried from prior state, not recomputed from new prices.

## Defect noted

Zero-fetch is indistinguishable from a successful update because the fetch helpers return empty containers on HTTP 451/exception and main() never asserts a minimum fetch count.

## Caveat

Fix: raise/::error when prices == 0 for a non-empty symbol list; require len(prices) > 0 before writing portfolio results.

## Method

Run id resolved from this workflow's own `/actions/workflows/crypto-test-portfolios.yml/runs?branch=main&per_page=5` endpoint (never borrowed from a neighbouring workflow); the newest scheduled run is reviewed. Every cited line above was re-checked programmatically as an exact substring of that run's own log after ANSI stripping. Executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing.
