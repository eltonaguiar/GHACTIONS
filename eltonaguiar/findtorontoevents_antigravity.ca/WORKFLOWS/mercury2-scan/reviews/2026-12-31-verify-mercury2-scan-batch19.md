# Verify mercury2-scan - 2026-12-31 (badge backlog, batch 19)

- Run: 53084275147 (schedule, main, success, created 2027-01-01T03:47:18Z)
- Verdict: **PROVISIONAL_GREEN**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
2027-01-01 03:48:57,548   [funding] BTCUSDT: all endpoints failed
Pushed successfully on attempt 1
[main 7d15687d]  Mercury 2 scan 2027-01-01T03:49:58Z [skip ci]
```

## Mechanism

Scanner ran (Active picks: 6, Closed: 672), committed 6 data files and pushed on attempt 1. The funding-rate leg failed for EVERY symbol tried (BTCUSDT, ETHUSDT, SOLUSDT, BNBUSDT, XRPUSDT, DOGEUSDT, ADAUSDT, AVAXUSDT, TRXUSDT, DOTUSDT, LINKUSDT, LTCUSDT all 'all endpoints failed'), so any funding-dependent signal is computed without funding data.

## Caveat

Funding endpoints dead fleet-wide for this run; the run stays green because the scanner treats funding as optional. Not a green data leg.

## Next run must show

A funding line with a real rate (or no funding warnings at all), plus a pushed scan commit.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
