# crypto-winner-scan — GREEN_VERIFIED

**Run:** 48371931649 (2026-12-09T18:17Z, `schedule`, `main`, conclusion: success)

## Cited log

```
=== Resolving past winner signals (4h+ old) ===
Resolved: 0 signals
Wins: 0 | Losses: 0 | Win Rate: 0%
=== Scanner Performance Leaderboard ===
Total signals: 609
Win rate: 40.2%
Avg PnL: -0.5%
Best: +28.4855% | Worst: -21.0332%
Resolved: 607 | Pending: 2
```

## The number that matters

This workflow resolves signals and reports the scanner's own live record: **609 signals, 607 resolved, 40.2% win
rate, average P&L −0.5%.** That is the direct answer to "would this be profitable if traded" for this source:
over 607 resolved signals the mean outcome is negative and the hit rate is below break-even for a symmetric
payoff. The best single trade (+28.49%) and worst (−21.03%) sit in the same population, so the tail is not
carrying the average.

## What is healthy about the run

The resolution step is real and idempotent (`Resolved: 0 signals` this cycle because nothing was 4h+ old), and
the leaderboard is computed from stored outcomes rather than from the run's own success. It is measuring, not
asserting.

## What it does not do

It does not gate on its own result. A 40.2% / −0.5% scanner keeps scanning; nothing here says "stop emitting
until expectancy is positive". That is a policy question for the emitters, not something the counter can decide.

## What the next run must show

A moving win rate and resolved count (609 → 610+), and — if any threshold is ever added — an explicit refusal
line when expectancy is negative rather than a silent continuation.
