# live-monitor-refresh - badge re-evidencing (batch 14, 2026-12-31)

- **Verdict:** GREEN_VERIFIED
- run: 53050589347 (schedule, main, success, 2026-12-31T22:45Z)
- workflow: .github/workflows/live-monitor-refresh.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-31T22:45:56.3290402Z Total:  39 updated
2026-12-31T22:46:04.9528631Z Signals generated: 9
```

## Mechanism

Refreshed 39 live prices, scanned 9 signals, ran the execute/expire/Kelly/portfolio legs (the gate reports all 7 masked steps succeeded) and applied learned parameters. Three crypto tickers (EOSUSD, FTMUSD, MKRUSD) failed every price source and stocks were skipped because the market was closed; the two runs immediately before this one failed, so the workflow is flaky even though this run did its work.

## Next run must show

next hourly run prints "Total:  <n> updated" and the gate line "# all 7 masked steps succeeded".

## Superseded

Previous latest review was replaced; its history remains under reviews/.
