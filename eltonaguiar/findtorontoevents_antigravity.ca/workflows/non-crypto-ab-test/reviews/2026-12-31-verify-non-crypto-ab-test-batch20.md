# Verify non-crypto-ab-test - 2026-12-31 (badge backlog, batch 20)

- Run: 53023918914 (newest run of this workflow, schedule, main)
- Verdict: **GREEN_VERIFIED**
- Evidence class: log-verified (every quoted line asserted as an exact substring of this run's log)

```log
[AB-Tester] Got prices for 22/22 symbols
Leader: B (Aggressive)  (+$562.77)
[main 553e3499] Auto-update non-crypto A/B test 2026-12-31 19:18 UTC [skip ci]
d52bb8d6d..ec1df2519  HEAD -> main
Pushed successfully on attempt 1
```

## Mechanism

Priced all 22 symbols, produced the A/B comparison (A NAV $10,027.69 / +0.28%; B NAV $10,590.46 / +5.9%; Sharpe 0.84 vs 4.46; leader B +$562.77), saved non_crypto_ab_report.json, committed 553e3499 (2 files, +49/-39), rebased and pushed d52bb8d6d..ec1df2519 on attempt 1.

## Caveat

Only yfinance DeprecationWarnings besides the report; no masked step.

## Next run must show

A fresh A/B report commit pushed on attempt 1 with 22/22 symbols priced.

## What this review did NOT do

No workflow YAML change, no PR, no issue comment for this row.
