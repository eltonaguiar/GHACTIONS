# Pre-registration — Round 59: selection accounting under the honest trial count (DSR ladder + CSCV PBO)

Written 2026-12-24 15:01 EST, BEFORE any number of this round was computed.
Backlog item: "DSR across the accumulated trial family" (carried since round 55, never run).

## Question
Round 55 reported DSR((20,)) = 0.926398 using N = 15 (the sign-vote momentum family on core-8 only).
That N is the narrow family, not the accumulated search. Does criterion 5 change when N is the honest
accumulated trial count, and is the family's own 15-of-21 config selection overfit (CSCV PBO)?

## Data and rule (frozen, nothing tuned)
- Rule: sign-vote momentum, legs {10,20,30,40,50}, 6bp per unit turnover, config (20,) — frozen since round 55.
- Universes (unchanged panels on disk):
  - core-8 `daily_ohlcv_<SYM>.json` (BTC ETH BNB ADA DOT DOGE SOL XRP), 999 return bars, split 700.
  - NEAR-group `daily_ohlcv_holdout_iter94.json` (NEAR AAVE RUNE LDO ALGO HBAR ICP POL), 832 bars, split 70/30.
  - APT-group `daily_ohlcv_holdout_iter93.json` (APT ARB OP SUI INJ SEI TIA PEPE), 999 bars, split 70/30.
- Primary metric per universe: OOS daily Sharpe of the equal-weight portfolio of the frozen config,
  deflated with the Bailey/Lopez de Prado DSR (same skew/kurt terms as round 55).

## Pre-registered computations (all declared now, no others)
A1. DSR ladder for config (20,): N in {15, 21, 835, 119879}.
    - 15 = round-55 family, 21 = full single/double-leg grid used by dsr_compute.py,
      835 = rows in docs/trial_registry.jsonl (enumerated), 119879 = sum(trials_total) in
      data/edge_rounds/results.jsonl (reported trials, accumulated across all 34 families / 305 rounds).
    - var_trial held at that panel's 15-config in-sample daily-SR variance (round-55 convention);
      sr0 = sqrt(var) * ((1-gamma)*z_{1-1/N} + gamma*z_{1-1/(N*e)}), gamma = 0.5772156649.
A2. N* inversion: largest N for which DSR >= 0.95 (bisection on N in [2, 1e7]), per universe.
A3. CSCV PBO over the 15-config family, S = 16 contiguous blocks, all C(16,8) = 12870 splits,
    rank-based logit, standard Bailey et al. definition (share of splits where the IS-best config
    ranks in the worse half OOS). Applied to the full return sample per universe (PBO is a
    selection diagnostic, so it uses all bars, not just OOS).
A4. Secondary, descriptive only: var_trial re-estimated from the accumulated registry
    (variance of the 289 numeric per-round best Sharpe values, annualised -> daily), DSR at N=835
    and 119879 recomputed under it.

## Pre-registered rule
- R1 (N-robust criterion 5): criterion 5 holds at honest N iff DSR >= 0.95 at N = 835 on all three universes.
- R2 (selection not overfit): PBO < 0.5 on all three universes (0.5 = the lane's iter98 gate).
- Outcome labels: `SELECTION_NOT_OVERFIT` if R2 passes on all three (descriptive; no promotion possible);
  `SELECTION_OVERFIT_FLAGGED` if R2 fails on any universe.
- This round can only demote or confirm. It cannot promote, unfreeze, or rescue criterion 3;
  no parameter is tuned on OOS data; trial ledger +0 (pure accounting, no new strategy trials).

Paper only, zero capital, no trade recommendation.
