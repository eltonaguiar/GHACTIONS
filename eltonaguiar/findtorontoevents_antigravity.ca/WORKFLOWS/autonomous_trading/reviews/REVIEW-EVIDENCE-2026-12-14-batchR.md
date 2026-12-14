# autonomous_trading — SILENT_FAILURE

**Verdict: SILENT_FAILURE**

**Run:** 49189174737 (schedule, 2026-12-14T01:04:10Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T02:50Z

## Cited log lines

```
2026-12-14T01:06:00.1007461Z 2026-12-14 01:06:00,100 - __main__ - WARNING - CoinGecko history failed for BTC-USD: You are trying to merge on datetime64[ns] and int64 columns for key 'timestamp'. If you wish to proceed you should use pd.concat
2026-12-14T01:06:01.6966245Z 2026-12-14 01:06:01,696 - __main__ - WARNING - CoinGecko failed for BTC-USD: 0, trying CryptoCompare...
2026-12-14T01:06:02.1491442Z 2026-12-14 01:06:02,148 - __main__ - INFO - Total Trades: 0
2026-12-14T01:06:07.2926619Z Pushed successfully on attempt 1
```

## What this establishes

The job exits 0, uploads trading-results-1247-49189174737 and commits trading_results.json, but the cycle it reports is empty: all 5 symbols (BTC/ETH/SOL/ADA/DOT-USD) failed CoinGecko — BTC with a hard pandas merge error, four with 'failed ...: 0' — and the CryptoCompare fallback logged no success line either. Equity stayed $10,000.00 with Total Trades: 0 and Return: +0.00%.

## Caveat

'0 trades' is not evidence of 'no signal': no symbol shows a successful price fetch anywhere in the run, so the three strategies never had data to evaluate. The BTC-USD path additionally raises a deterministic bug — 'You are trying to merge on datetime64[ns] and int64 columns for key timestamp'. Green badge, artifact written, zero market analysis performed.

## Method

Run id resolved from this workflow's own runs endpoint (`branch=main`) — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring of it; executor echoes (`[command]`, step `with:` blocks, YAML bodies) were excluded, so no line here is source code printed into the log.
