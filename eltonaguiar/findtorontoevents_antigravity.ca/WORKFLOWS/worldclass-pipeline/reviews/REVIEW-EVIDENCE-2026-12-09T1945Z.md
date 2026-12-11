> **Superseded 2026-12-11.** Kept as history. The current verdict is `GREEN_VERIFIED`, established on
> run `48643622286` (2026-12-10T20:45:37Z) in `2026-12-11-recovered-green.md`.

# worldclass-pipeline — SILENT_FAILURE (a correction to my own correction)

**Run:** 48157445404 (2026-12-08T20:45Z, `schedule` `45 20 * * 1-5` on `main`, conclusion: success)
**Historical verdict (superseded):** SILENT_FAILURE — I first promoted this to GREEN_VERIFIED on the strength of a successful
API write, then found an ERROR line that the same run masked.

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

## Why the promotion was wrong

My first pass read the successful path and missed the failure beside it. The same run logs:

```
2026-12-08 20:56:09 [utils] ERROR: POST ingest_regime: Error — Missing market data
2026-12-08 20:56:09 [options_flow] WARNING: API post error: Missing market data
```

`POST ingest_regime` **failed** with "Missing market data" while the run concluded success — the workflow
carries `continue-on-error: 8`, so a failed ingest is invisible in the conclusion. The macro POST that
succeeded later ("Macro data saved to API successfully") is a different payload, so a green macro write
does not cover a failed regime ingest.

The rule this trips: **one successful side effect does not make a run green-verified when another side
effect in the same run errored.** I applied "does it persist?" and stopped there.

## Measuring notes

1. The older review in this folder cites `module_not_found x7`; that does not reproduce in this run
   (`module_not_found` 0, `ModuleNotFoundError` 0, `No module named` 0). The verdict held; the stated
   mechanism did not. Replaced with the ERROR line above.
2. The row's recorded "latest run" was a 0-job startup failure on `fix/forward-trackers-20261209`. Against
   `branch=main` the latest is this 2026-12-08 run.

## What the next run must show

A VIX value present in the regime payload (or an explicit "no VIX, regime computed without it" marker),
and an HMM that either converges or states that it fell back.

## Measuring note

This row's recorded "latest run" was on `fix/forward-trackers-20261209` (0 jobs, startup failure). Against
`branch=main` the latest is this successful run from 2026-12-08. Branch-polluted rows must be read with
`branch=main` before a verdict is quoted.
