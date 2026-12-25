# PREREG iter111 - H82: is H79's funding-score "INFORMATIVE" verdict robust to overlap, or just persistence?

Iteration: 111 (2026-12-25). Lane: crypto-only. Written 2026-12-25 00:11 EST, BEFORE any number of this iteration.
Type: descriptive audit on the frozen axis (`daily_ohlcv_full_iter101.json`, 8 symbols, N=2,319; `funding_rates_iter99.json` frozen).
ZERO new strategy trials. No refetch. No parameter tuning.

## Why
H79 (iter108) measured Spearman(score, next-7-day sum of funding) at 322 weekly dates and found
mean rho +0.5139 (score60) and +0.5322 (score24), both "INFORMATIVE" under an i.i.d.-date bootstrap.
Two weaknesses are inherent to that measurement and were never checked:
(1) the 7-day target windows OVERLAP across consecutive weekly dates, so the i.i.d. date bootstrap
    understates the standard error;
(2) funding is highly persistent, so predicting the funding LEVEL may say nothing about whether the
    score predicts funding DRIFT (a change), which is what a selection score would need.

## Measurements (same 322 rebalance dates, same score60 / score24 definitions as H79, same spearman)
1. LEVEL target (reproduce H79): rho_level per date = Spearman(score, sum of daily funding over st..st+6).
   - MOVING-BLOCK bootstrap: 5000 draws, circular blocks of 7 consecutive dates (block = 1 week x 7 = 49 days
     covers the target overlap), seed 82, 95% percentile CI of the mean.
2. DRIFT target: rho_drift per date = Spearman(score, mean daily funding over st+1..st+7 - mean daily funding over st-60..st-1).
   - i.i.d.-date bootstrap 5000 draws, seed 82, 95% CI; chronological half split.

## Pre-registered pass rules (fixed now)
- LEVEL_ROBUST  iff for BOTH scores: mean rho_level > 0 AND the 7-week block-bootstrap 95% CI excludes 0.
  Else LEVEL_FRAGILE (H79's CI was too narrow; the verdict is downgraded, not the point estimate).
- DRIFT_INFORMATIVE iff for a score: mean rho_drift > 0 AND i.i.d. 95% CI excludes 0 AND both halves > 0.
  DRIFT_MEAN_REVERTING iff CI excludes 0 with mean < 0 (informative, opposite sign - reported as such, not spun).
  Else PERSISTENCE_ONLY: the H79 result is explained by funding persistence alone and carries no drift information.
- No score is promoted to a strategy by this test; no promotion ledger entry; iter22 rejection stands regardless.

## What counts as success
A clear reading of both rules with the numbers written to `h82_overlap_drift_iter111.json`.
