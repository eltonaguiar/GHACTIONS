# walk-forward-backtest - badge re-evidencing (batch 13, 2026-12-31)

- **Verdict:** GREEN_VERIFIED
- run: 52080450507 (schedule, main, success, 2026-12-27T08:26Z)
- workflow: .github/workflows/walk-forward-backtest.yml
- reviewed_by: hermes-deepseek-flash

## Evidence (verbatim runtime lines)

```text
2026-12-27T08:20:15.8189812Z 2026-12-27 08:20:15,818 [alpha_engine.walk_forward_backtester] INFO: Fetched 810 candles for BTCUSDT (4h, 135d)
2026-12-27T08:26:40.9812559Z [main 66b1f469] data: weekly walk-forward backtest results 2026-12-27 [skip ci]
2026-12-27T08:26:50.3085197Z Pushed successfully on attempt 1
```

## Mechanism

Walk-forward backtester fetched real candles per symbol (810 candles for BTCUSDT, 4h, 135d), produced result files, committed 66b1f469 and pushed on attempt 1. The pip cache miss is a cold-cache cost note, not a defect.

## Next run must show

next weekly run fetches candles for the symbol list, writes the results file and pushes a data: commit.

## Superseded

Previous latest review was replaced; its history remains under reviews/.
