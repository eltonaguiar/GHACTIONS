# Badge batch 134 - breakout-arena

- **Verdict:** GREEN_VERIFIED
- **Run:** [52649994083](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52649994083) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:45:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint (`gh run list --workflow breakout-arena.yml`); log read from `gh run view 52649994083 --log`.

## Mechanism

All three scanners ran against live market data (BTC $48,163.41, 500 candles, 15 S/R levels, 19 historical spikes) and wrote their dashboards. Zero signals was a filter outcome, not a crash: ATR ratio 0.882x (< 0.9x required) and volume ratio 0.16x (< 1.3x), and Approach B's only ML candidate scored 0.550 (< 0.65). Approach B shows 44 closed picks, equity $9,961.77, drawdown 0.4% and win rate 0.0% - a performance problem worth an operator look, not a workflow failure. No commit because no data file changed. Residual risk: each scanner is invoked with `|| echo "Approach X failed"`, so a scanner crash would still exit green; none fired this run.

## Cited runtime evidence (verbatim)

```
2026-12-30T00:56:31.3368130Z [Approach A] Scan complete.
2026-12-30T00:56:42.1517960Z 2026-12-30 00:56:42 [Approach-B] Fetched 4h data for 9/9 pairs
2026-12-30T00:56:42.2621893Z 2026-12-30 00:56:42 [Approach-B]   Active: 0 | Closed: 44 | New: 0 | Equity: $9961.77 | Drawdown: 0.4%
2026-12-30T00:56:45.0422173Z No changes to commit
```

## What the next run must show

No "Approach X failed" line; if the market filters stay closed, the dashboards must still be rewritten with a fresh scan timestamp.
