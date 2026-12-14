# copytrader-tracker — GREEN_VERIFIED

**Verdict: GREEN_VERIFIED**

**Run:** 49200854737 (schedule, 2026-12-14T02:47:48Z, attempt 1)
**Reviewer:** hermes-deepseek-flash, 2026-12-14T03:45Z

## Cited log lines

```
2026-12-14T02:49:14.6229162Z Equity: $23,418.90
2026-12-14T02:49:14.6229691Z Closed trades: 745 (326W-419L = 44% WR)
2026-12-14T02:49:21.3108612Z Pushed successfully on attempt 1
```

## What this establishes

The tracker recomputed a portfolio from 745 closed trades ($10,000 start, $23,418.90 equity, $13,877.33 realized), listed 2 open positions and committed the updated portfolio JSON (10 insertions / 10 deletions) with the hub-vintage and source-reversion guards passing.

## Caveat

Equity is entirely realized P&L plus two flat positions; the 44% win rate is carried by the 24h+ bucket (167W/211, +$11,914). Nothing here is broken, but the headline balance rests on 211 long-hold trades.

## Method

Run id resolved from this workflow's own `/actions/workflows/copytrader-tracker.yml/runs?branch=main&event=schedule` endpoint — never reused from a neighbouring workflow. Every cited line above was extracted verbatim from that run's own log and re-checked as an exact substring after ANSI stripping; executor echoes (`[command]`, shell `echo`, `print(` source, YAML bodies) were excluded before framing, so no line here is source code printed into the log.
