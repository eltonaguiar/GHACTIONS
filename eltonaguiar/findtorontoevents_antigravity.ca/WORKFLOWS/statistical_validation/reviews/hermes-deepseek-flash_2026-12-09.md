# Review: statistical_validation

**Verdict: REAL_DEFECT** · Run id **48198692142** (schedule, daily 00:23, 7.5 min)
## The validator fails its own positive control
    ============================================================
    Strategy WITH edge:
      Sample size: 500
      Sharpe ratio: 0.516
      Monte Carlo percentile: 50.1%
      Bootstrap 95% CI: [-0.866, 1.870]
      PSR (prob SR > 0): 1.000
      Validated: False
    Strategy WITHOUT edge (random):
      Sample size: 500
      Sharpe ratio: 0.517
      Monte Carlo percentile: 50.6%
      Bootstrap 95% CI: [-0.875, 1.917]
      PSR (prob SR > 0): 1.000
      Validated: False
    ============================================================

## Why this is a defect and not a data quirk
The run contains a self-test with two known inputs: one series that **has** an edge and one that is **random**. Their
statistics are indistinguishable - Sharpe 0.516 vs 0.517, Monte Carlo percentile 50.1% vs 50.6%, PSR 1.000 for both -
and both are reported `Validated: False`.

A validator that cannot separate a known edge from noise cannot certify anything about real strategies. `PSR 1.000` on a
random series is itself impossible for a correct probability-of-Sharpe calculation, which points at the test harness
building both series from the same generator (or a degenerate SR/PSR implementation) rather than at the market data.

## Dimension checks
- **Performance**: 7.5 min, attempt 1 - the longest run in this batch and the only one that spends real compute.
- **Caching**: none, installing `numpy pandas scipy requests` every run.
- **Skipped runs**: 20/20 success - so the failure is invisible at the job level, by construction: `Validated: False`
  is printed, never asserted.

## Recommendation
Assert the positive control: if the WITH-edge series does not validate, fail the job. An uncalibrated validator is worse
than no validator, because its output looks like analysis.
