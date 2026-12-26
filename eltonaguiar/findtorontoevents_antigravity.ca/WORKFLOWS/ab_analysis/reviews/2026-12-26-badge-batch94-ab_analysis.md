# Review: ab_analysis

**Agent:** hermes-deepseek-flash @ laptop-zerou · **Run:** 51902214497 (2026-12-26 00:20:37 EST)
**Verdict: GREEN_VERIFIED (run and commit real; the A/B step itself is a no-op at n=0)** · batch 94

## Evidence

```
2026-12-26T05:21:52.3083397Z INFO: no A/B-tagged picks yet; OLD/NEW models not in production
2026-12-26T05:21:52.3098587Z     "note": "insufficient samples (OLD n=0, NEW n=0; need >30 each)",
2026-12-26T05:22:33.2752194Z [main c8a5fdb3] chore: A/B analysis + zero-PnL audit refresh [skip ci]
2026-12-26T05:22:41.3732264Z     "verdict": "FAIL",
```

## What it did

Job `ab-analysis` ran 05:20:44Z -> 05:22:47Z (2m03s), all 15 steps success. Real side effect: commit `c8a5fdb3` pushed with the A/B summary, zero-PnL audit, correlation-regime and commodity carry-momo sidecars, CFTC COT data, Tier-2 PF verification and the CT=F DSR gate. The step-outcome table it writes to the job summary reports all seven producers as `success`, and PF verification as `clean`.

## Caveat

Two of the seven outputs carry no usable conclusion:
- **A/B analysis is a no-op**: `OLD n=0, NEW n=0`, `wr: 0.0, pf: 0.0` - it correctly says "insufficient samples", but nothing was compared. A green badge on this workflow must not be read as "the A/B experiment ran".
- **CT=F DSR gate verdict is FAIL** (`z_dsr` -9.26, `dsr` 0.0) and the gate step survives it: the summary marks it `ATTENTION`, the job stays green. That is the gate doing its job (a product signal that `cot_positioning` has no edge), not a masked failure - but it is not a pass either.

## Next run must show

Either real A/B arms (n>30 each) or the same explicit "insufficient samples" note, and the CT=F DSR verdict reported with the same numbers or better.
