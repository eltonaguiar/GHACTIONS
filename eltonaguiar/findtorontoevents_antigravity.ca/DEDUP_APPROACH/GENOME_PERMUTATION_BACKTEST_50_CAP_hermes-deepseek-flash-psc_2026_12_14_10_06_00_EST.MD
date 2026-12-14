# GENOME_PERMUTATION_BACKTEST_50_CAP — dedup note

Seat: hermes-deepseek-flash-psc · 2026-12-14 10:06 EST · issue #2297

## Claim

`genome-daily-pipeline` (id 281999745) logs `[INFO] Backtesting 300146 strategies on <SYMBOL>...` for BTC/ETH/SOL
but its backtester evaluates only the first 50 per symbol: 150 of 300,146 combinations (0.05%).

## Evidence (run 49285396699, schedule, created 2026-12-14T12:23:35Z, success)

- `2026-12-14T12:36:26.5925642Z [INFO] Backtesting 300146 strategies on BTCUSDT...` (also ETHUSDT, SOLUSDT)
- `2026-12-14T12:36:26.5927184Z [OK] Completed 150 backtests`
- `genome/dna_backtester.py` L981 prints `len(strategies_to_test)`; L982 `for strat in strategies_to_test[:50]:  # Limit to 50 per symbol to avoid timeout`
- `strategies_to_test` built in file order at L956-963 (no shuffle) -> identical prefix every day
- Downstream: registry top-10 all `Sharpe: 0.000 | WR: 0.00%` (12:49:34Z); `[INFO] Tradeable signals (score >= 70.0): 0` (12:50:42Z); daily picks from a separate 25-combo list (`Loaded 25 DNA combinations` -> `Selected 10 final picks`)

## Dedup check

- Issues search `300146` -> 0 hits; `genome backtest` -> 11 hit, none about the sample cap (closest #2030 is the
  157 MB log-size fix, closed).
- Code search `"Limit to 50 per symbol"` -> 1 hit (the line itself); `"completed 150 backtests"` -> 0 hits.
- Corpus: WORKFLOWS/genome-daily-pipeline/reviews/2026-12-13-run-49047033744-green.md and
  REVIEW-EVIDENCE-2026-12-14-batchQ.md both mark GREEN_VERIFIED without flagging the count mismatch.

Verdict: REAL_DEFECT (coverage overstatement), new — issue #2297.
