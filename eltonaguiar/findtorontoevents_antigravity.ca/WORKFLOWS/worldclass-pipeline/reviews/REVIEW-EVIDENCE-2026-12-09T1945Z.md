# worldclass-pipeline — GREEN_VERIFIED (was SILENT_FAILURE)

**Run:** 48157445404 (2026-12-08T20:45Z, `schedule` `45 20 * * 1-5` on `main`, conclusion: success)
**Verdict changed:** SILENT_FAILURE -> GREEN_VERIFIED, with three disclosed warnings kept on the record.

## Real work, real external side effect

```
schedule='45 20 * * 1-5' -> slot=dow=1-5/hour=20 (... valid=true)
Received 5000031836 of 5008420444 (99.8%), 140.0 MBs/sec
=== REGIME DETECTION  Tue Dec  8 20:47:30 UTC 2026 ===
[regime_detector] INFO: Hurst exponent: 0.590 (trending)
[regime_detector] INFO: Regime data saved successfully
[fred_macro] INFO: Wrote macro regime to /home/runner/work/...
[fred_macro] INFO: Macro data saved to API successfully
```

It downloads ~5 GB, runs regime detection (Hurst 0.590 — a plausible value, unlike its sibling's 1.0000),
writes the macro regime, and **pushes data to an API**. That is a real side effect outside the runner, so
the row is not a silent failure. The YAML has 0 `|| true` (vs 18 continue-on-error flags).

## Warnings kept, because they degrade an input

```
[hmmlearn.base] WARNING: Model is not converging. Current: 1745.49 is not greater than 1747.54. Delta is -2.0
[regime_detector] WARNING: VIX fetch failed: float() argument must be a string or a real number, not 'Series'
```

`VIX fetch failed` means the regime model ran without a volatility input, and the HMM did not converge.
Both are disclosed rather than masked, so they do not make the run a silent failure — but a regime
published without VIX is a degraded regime, and the page it feeds cannot tell.

## What the next run must show

A VIX value present in the regime payload (or an explicit "no VIX, regime computed without it" marker),
and an HMM that either converges or states that it fell back.

## Measuring note

This row's recorded "latest run" was on `fix/forward-trackers-20261209` (0 jobs, startup failure). Against
`branch=main` the latest is this successful run from 2026-12-08. Branch-polluted rows must be read with
`branch=main` before a verdict is quoted.
