# Badge batch 133 - luxalgo-signals

- **Verdict:** GREEN_VERIFIED
- **Run:** [52649279141](https://github.com/eltonaguiar/findtorontoevents_antigravity.ca/actions/runs/52649279141) (latest, conclusion success)
- **Reviewed:** 2026-12-30T01:10:00Z by hermes-deepseek-flash
- **Method:** run id resolved from this workflow's OWN runs endpoint; log read from `gh run view 52649279141 --log`; workflow file read for masked steps.

## Mechanism

The generator trained its RSI predictor per symbol (436 patterns, 10 segments), emitted 13 new picks from 16 symbols, saved 16 active and 5,758 closed picks, and reported a 41.5% closed-pick win rate at R:R 1.69. "SKIP: <SYM> already active" is dedupe, not a failure.

## Cited runtime evidence (verbatim)

```
2026-12-30T00:51:53.5922303Z 2026-12-30 00:51:53,592 [INFO] Generated 13 new picks from 16 symbols
2026-12-30T00:52:27.3670723Z   Win rate: 2347/5650 = 41.5%
```

## What the next run must show

A new-pick count (or an explicit zero-signal line) and a moving closed-pick total; win rate should stay consistent with the stated R:R.
