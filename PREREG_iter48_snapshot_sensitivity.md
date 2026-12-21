# Pre-registration - Iteration 48 (written BEFORE computing)
Time: 2026-12-20 14:47 EST (cron run)
Question: is the frozen funding_tilt (30,2) forward-clock OOS Sharpe stable across the
two on-disk daily_ohlcv snapshots that nominally cover the same market?
(iter47 note: OOS 1.278 on freshly fetched data vs 0.905 previously logged)

Setup: identical harness to iter47 (fw30,k2,price-only,weekly,dollar-neutral,10bp,START60,
70/30 chronological IS/OOS split, same funding_rates_iter16.json), run once against
daily_ohlcv_iter31_prev.json (snapshot A) and once against daily_ohlcv.json (snapshot B).
No parameter tuning. No new trials.

Pre-registered pass rule (ROBUST):
  |OOS_sharpe(A) - OOS_sharpe(B)| <= 0.10
Verdict otherwise: NOT_ROBUST -> forward-clock OOS marks are snapshot-uncertain and
must keep NOT_PROVEN status (no promotion, no unfreeze).

Also reported (descriptive, not gating): bar counts and date ranges of each snapshot.
